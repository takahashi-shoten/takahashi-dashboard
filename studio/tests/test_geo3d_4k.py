import io
import json
from unittest.mock import Mock

import pytest
import requests

from studio import geo3d_4k as transfer, youtube as yt


@pytest.fixture
def package(monkeypatch):
    monkeypatch.setattr(transfer, "CHUNK", 16)
    files = {"title.txt": b"New cut", "description.txt": b"Description",
             "preview.jpeg": b"\xff\xd8thumbnail"}
    video = b"0000ftyp" + bytes(range(31))
    draft = {"id": 42, "draft": True, "tag_name": "geo3d-review-" + "a" * 24}
    assets = {}
    uploads = []

    def api(endpoint, *args):
        def record(name):
            data = assets[name]
            return dict(name=name, id=list(assets).index(name), size=len(data), state="uploaded",
                        digest="sha256:" + transfer.digest(data))

        if endpoint == transfer.BASE + "/42":
            return json.dumps(draft)
        if endpoint == transfer.BASE + "/42/assets?per_page=100":
            return json.dumps([record(k) for k in assets])
        if endpoint.startswith(transfer.BASE + "/assets/"):
            return list(assets.values())[int(endpoint.split("/")[-1])]
        assert endpoint.startswith("https://uploads.github.com/" + transfer.BASE + "/42/assets?name=")
        name = endpoint.split("=")[-1]
        assert name not in assets
        with open(args[-1], "rb") as f:
            assets[name] = f.read()
        uploads.append(name)
        return json.dumps(record(name))

    monkeypatch.setattr(transfer, "api", api)
    return files, video, draft, assets, uploads


def test_round_trip_resume_and_check(package, tmp_path):
    files, video, _, assets, uploads = package
    master = transfer.digest(video)
    pin = transfer.prepare(io.BytesIO(video), files, master)
    assert not assets
    assert transfer.prepare(io.BytesIO(video), files, master, "42") == pin
    assert len(uploads) == 6
    del assets["part-001"]
    transfer.prepare(io.BytesIO(video), files, master, "42")
    assert len(uploads) == 7 and uploads[-1] == "part-001"
    transfer.fetch("42", pin, tmp_path)
    assert (tmp_path / "review.mp4").read_bytes() == video
    for name, data in files.items():
        assert (tmp_path / name).read_bytes() == data


@pytest.mark.parametrize("bad", ["published", "other", "part", "missing", "title", "thumbnail", "pin"])
def test_fail_closed(package, bad, tmp_path):
    files, video, draft, assets, _ = package
    pin = transfer.prepare(io.BytesIO(video), files, transfer.digest(video), "42")
    if bad == "published":
        draft["draft"] = False
    elif bad == "other":
        draft["tag_name"] = "unrelated"
    elif bad == "part":
        assets["part-000"] = b"x" * 16
    elif bad == "missing":
        del assets["part-001"]
    elif bad == "title":
        assets["title.txt"] = b"different"
    elif bad == "thumbnail":
        assets["preview.jpeg"] += b"x"
    else:
        pin = "0" * 64
    with pytest.raises(transfer.Invalid):
        transfer.fetch("42", pin, tmp_path)
    assert not (tmp_path / "title.txt").exists()


def test_wrong_master_or_resume(package):
    files, video, _, assets, _ = package
    with pytest.raises(transfer.Invalid):
        transfer.prepare(io.BytesIO(video), files, "0" * 64)
    assets["part-000"] = b"unexpected"
    with pytest.raises(transfer.Invalid):
        transfer.prepare(io.BytesIO(video), files, transfer.digest(video), "42")


def test_probe_rejects_old_cut_and_wrong_size(monkeypatch):
    video = dict(codec_type="video", codec_name="h264", width=3840, height=2160, duration="338")
    audio = dict(codec_type="audio", codec_name="aac", duration="338")
    report = {"streams": [video, audio], "format": {"duration": "338"}}
    monkeypatch.setattr(transfer.subprocess, "check_output", lambda *a, **k: json.dumps(report))
    transfer.probe("movie", "338")
    with pytest.raises(transfer.Invalid):
        transfer.probe("movie", "331")
    video["width"] = 1920
    with pytest.raises(transfer.Invalid):
        transfer.probe("movie", "338")


def reply(status, end=None):
    response = Mock(status_code=status, headers={} if end is None else {"Range": f"bytes=0-{end}"})
    response.json.return_value = {"id": "ok", "status": {"privacyStatus": "private"}}
    return response


@pytest.fixture
def upload(tmp_path, monkeypatch):
    monkeypatch.setattr(yt, "UPLOAD_CHUNK", 4)
    monkeypatch.setattr(yt, "access_token", lambda session: "test")
    monkeypatch.setattr(yt.time, "sleep", lambda delay: None)
    path = tmp_path / "review.mp4"
    path.write_bytes(b"0123456789")
    session = Mock()
    session.post.return_value = Mock(status_code=200, headers={"Location": "https://example.org/session"})
    return session, lambda: yt.upload_video(path, "Test", session=session)


def test_partial_chunk_and_lost_last_response(upload):
    session, send = upload
    session.put.side_effect = [reply(308, 1), reply(503), reply(308, 5),
                               requests.Timeout(), reply(201)]
    assert send() == "ok"
    session.post.assert_called_once()
    assert session.post.call_args.kwargs["headers"]["X-Upload-Content-Length"] == "10"
    assert [(c.kwargs["headers"]["Content-Range"], c.kwargs["data"])
            for c in session.put.call_args_list] == [
        ("bytes 0-3/10", b"0123"), ("bytes 2-5/10", b"2345"), ("bytes */10", b""),
        ("bytes 6-9/10", b"6789"), ("bytes */10", b"")]


@pytest.mark.parametrize("responses", [
    [reply(308, 7)], [reply(200)], [reply(403)], [reply(308, 3), reply(308, 1)],
    [reply(503)] * 6, [reply(308)] * 6,
])
def test_uncertain_or_failed_never_restarts(upload, responses):
    session, send = upload
    session.put.side_effect = responses
    with pytest.raises(yt.YouTubeError):
        send()
    session.post.assert_called_once()


def test_normal_last_chunk_and_visibility(upload):
    session, send = upload
    session.put.side_effect = [reply(308, 3), reply(308, 7), reply(201)]
    assert send() == "ok"
    init = json.loads(session.post.call_args.kwargs["data"])
    assert init["status"]["privacyStatus"] == "private"
    assert session.put.call_args.kwargs["data"] == b"89"
    assert session.put.call_args.kwargs["headers"]["Content-Range"] == "bytes 8-9/10"


def test_draft_creation(monkeypatch, tmp_path, package, capsys):
    for name, data in package[0].items():
        (tmp_path / name).write_bytes(data)
    api = Mock(return_value='{"id":42,"draft":true}')
    monkeypatch.setattr(transfer, "api", api)
    monkeypatch.setattr(transfer.sys, "argv", ["geo3d_4k", "create-draft", "--folder", str(tmp_path)])
    transfer.main()
    assert capsys.readouterr().out.strip() == "42"
    api.assert_called_once()
    assert "draft=true" in api.call_args.args
    assert api.call_args.args[0] == transfer.BASE
