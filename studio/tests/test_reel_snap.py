import shutil
import subprocess

import pytest

from studio import reel_snap as r

needs_ffmpeg = pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg missing")


def test_snap_end_to_next_pause_and_start_back():
    sil = [(0.0, 1.0), (9.0, 9.8), (20.0, 21.0)]
    s, e, note = r.snap(10.0, 18.0, sil)
    assert (round(s, 2), round(e, 2)) == (9.6, 20.25) and "end_snapped" in note and "start_snapped" in note


def test_snap_end_already_in_pause_and_no_pause_pad():
    assert r.snap(5.0, 20.5, [(20.0, 21.0)])[2][0] == "end_in_pause"
    s, e, note = r.snap(5.0, 20.0, [])
    assert e == 21.5 and "end_padded_no_pause" in note


def test_consensus():
    a = [{"start": "00:10", "end": "00:30"}, {"start": "01:00", "end": "01:20"}]
    b = [{"start": "00:12", "end": "00:31"}, {"start": "05:00", "end": "05:20"}]
    assert [m["start"] for m in r.consensus(a, b)] == ["00:10"]


@needs_ffmpeg
def test_silences_on_synthetic_audio(tmp_path):
    f = tmp_path / "t.wav"
    # tone 0-3s, silence 3-5s, tone 5-8s
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "sine=frequency=440:duration=8", "-af", "volume=enable='between(t,3,5)':volume=0", str(f)], check=True)
    sil = r.silences(f)
    assert any(abs(s - 3.0) < 0.2 and abs(e - 5.0) < 0.2 for s, e in sil)
    s, e, note = r.snap(1.0, 2.6, sil)
    assert 2.9 < e < 3.6 and "end_snapped" in note
