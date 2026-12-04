import shutil
import subprocess

import pytest

from studio import footage_short, reel_check

pytestmark = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="ffmpeg not installed")


def _mk(path, w, h, secs, color="0x884488"):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c={color}:s={w}x{h}:r=30:d={secs}", "-pix_fmt", "yuv420p", str(path)], check=True)


def _good_spec(tmp_path):
    _mk(tmp_path / "a.mp4", 1080, 1920, 5)
    return {"clips": [{"path": str(tmp_path / "a.mp4"), "start": 0, "end": 5}], "telops": [{"at": 0.2, "dur": 2, "text": "帯を結ぶ手元"}],
            "cta": "ご予約はDMかお電話へ", "cta_seconds": 2, "out": str(tmp_path / "o.mp4")}


def test_good_reel_passes(tmp_path):
    spec = _good_spec(tmp_path)
    out = footage_short.build(spec)
    r = reel_check.check_reel(out, spec)
    assert r["ok"], r["problems"]


def test_injected_defects_are_detected(tmp_path):
    spec = _good_spec(tmp_path)
    out = footage_short.build(spec)
    # D1 wrong resolution
    bad = tmp_path / "wide.mp4"
    _mk(bad, 1920, 1080, 6)
    assert any("resolution" in p for p in reel_check.check_reel(bad, spec)["problems"])
    # D2 too long telop in the spec
    spec2 = dict(spec, telops=[{"at": 0, "dur": 2, "text": "これは十一文字を超える長いテロップです"}])
    assert any("telop too long" in p for p in reel_check.check_reel(out, spec2)["problems"])
    # D3 black video
    black = tmp_path / "black.mp4"
    _mk(black, 1080, 1920, 8, "black")
    assert any("black" in p for p in reel_check.check_reel(black, spec)["problems"])
    # D4 AI imagery without a label
    spec4 = dict(spec, clips=[{"path": "studio/assets/kitsuke_demo/x.jpg", "seconds": 3}])
    assert any("AI生成" in p for p in reel_check.check_reel(out, spec4)["problems"])
    # D5 too short
    short = tmp_path / "short.mp4"
    _mk(short, 1080, 1920, 2)
    assert any("< 5s" in p for p in reel_check.check_reel(short, spec)["problems"])


def test_run_job_logs_one_row(tmp_path):
    spec = _good_spec(tmp_path)
    import json
    (tmp_path / "job1.json").write_text(json.dumps(spec), encoding="utf-8")
    log = tmp_path / "log.csv"
    r = reel_check.run_job(tmp_path / "job1.json", log)
    assert r["ok"] and r["total_seconds"] > 0
    rows = log.read_text(encoding="utf-8").strip().splitlines()
    assert len(rows) == 2 and rows[0].startswith("job_id,")


def test_telop_crossing_scene_change_is_detected():
    spec = {"clips": [{"path": "a.jpg", "seconds": 3}, {"path": "b.jpg", "seconds": 3}], "xfade": 0.4,
            "telops": [{"at": 0.3, "dur": 2.5, "text": "長すぎ"}]}
    assert reel_check.scene_starts(spec) == [0.0, 2.6]
    assert reel_check.telop_boundary_crossings(spec) == [("長すぎ", 2.6)]
    spec["telops"] = [{"at": 0.3, "dur": 2.0, "text": "ok"}]
    assert reel_check.telop_boundary_crossings(spec) == []
