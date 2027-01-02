import hashlib
from unittest.mock import Mock

import pytest

from studio import geo3d_stage as stage


@pytest.fixture
def review(tmp_path, monkeypatch):
    for name, data in [("review.mp4", b"0000ftypmp42"), ("title.txt", b"Title?"),
                       ("description.txt", b"Test"), ("preview.jpeg", b"\xff\xd8jpg")]:
        (tmp_path / name).write_bytes(data)
    monkeypatch.setattr(stage, "CHANNEL_SHA256", hashlib.sha256(b"target").hexdigest())
    monkeypatch.setattr(stage.youtube, "access_token", lambda session: "fake")
    channel = {"id": "target", "contentDetails": {"relatedPlaylists": {"uploads": "list"}}}
    row = {"id": "item", "snippet": {"channelId": "target", "title": "Title?"},
           "status": {"privacyStatus": "private", "uploadStatus": "processed"}}
    history = []
    session = Mock(headers={})
    session.post.return_value.json.return_value = {"items": [{}]}

    def read(session, resource, **params):
        if resource == "channels":
            return {"items": [channel]}
        if resource == "playlistItems":
            if not params.get("pageToken"):
                return {"items": [], "nextPageToken": "second"}
            return {"items": [{"contentDetails": {"videoId": i}} for i in history]}
        assert resource == "videos"
        return {"items": [row]}

    def upload(*args, **options):
        assert options["privacy"] == "private" and options["synthetic_media"]
        row["snippet"]["tags"] = options["tags"]
        history.append("item")
        return "item"

    send = Mock(side_effect=upload)
    monkeypatch.setattr(stage, "read", read)
    monkeypatch.setattr(stage.youtube, "upload_video", send)
    return lambda mode: stage.review(tmp_path, mode, session), session, send, history, row, channel


def test_inspect_and_reject_public(review):
    run, session, send, *_ = review
    run("inspect")
    for mode in ("publish", "thumbnail", ""):
        with pytest.raises(stage.Stop):
            run(mode)
    send.assert_not_called()
    session.post.assert_not_called()


def test_wrong_destination(review):
    run, session, send, _, _, channel = review
    channel["id"] = "other"
    with pytest.raises(stage.Stop, match="Wrong channel"):
        run("stage")
    send.assert_not_called()


def test_manual_duplicate_second_page(review):
    run, session, send, history, row, _ = review
    history.append("item")
    row["snippet"]["title"] = " Title？ "
    with pytest.raises(stage.Stop, match="Possible duplicate"):
        run("stage")
    send.assert_not_called()


def test_retry_thumbnail_never_reuploads(review):
    run, session, send, *_ = review
    session.post.return_value.ok = False
    with pytest.raises(stage.Stop, match="Retry only"):
        run("stage")
    session.post.return_value.ok = True
    run("stage")
    run("thumbnail")
    send.assert_called_once()
    assert session.post.call_count == 2


@pytest.mark.parametrize("field,value", [("privacyStatus", "public"), ("uploadStatus", "failed")])
def test_recheck_after_upload(review, field, value):
    run, session, send, _, row, _ = review
    row["status"][field] = value
    with pytest.raises(stage.Stop):
        run("stage")
    session.post.assert_not_called()


def test_incomplete_history(review):
    run, session, send, history, *_ = review
    history.append("missing")
    with pytest.raises(stage.Stop, match="Incomplete"):
        run("stage")
    send.assert_not_called()
