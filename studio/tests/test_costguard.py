import csv
import os

import pytest

from studio import cost_guard, costlog, pricing


@pytest.fixture
def led(tmp_path, monkeypatch):
    p = tmp_path / "costs.csv"
    monkeypatch.setenv("COST_LEDGER", str(p))
    monkeypatch.delenv("COST_OVERRIDE_APPROVED", raising=False)
    (tmp_path / "COST_CAPS.json").write_text('{"monthly_jpy": 1000, "daily_jpy": 300}')
    return p


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def test_record_call_official_price(led):
    cost_guard.record_call("gemini", "gemini-3.1-flash-image", 0, 1558, images=1, run_id="t")
    r = rows(led)[0]
    assert r["images"] == "1" and "official_search" in r["basis"]
    assert abs(float(r["jpy_high"]) - 1558 * 60 / 1e6 * 150) < 0.1 and r["jpy_low"] == r["jpy_high"]


def test_unknown_price_is_upper_bound_only(led):
    cost_guard.record_call("gemini", "gemini-pro-latest", 1000, 1000, run_id="t")
    r = rows(led)[0]
    assert r["jpy_low"] == "0" and float(r["jpy_high"]) > 0 and "assumed_upper" in r["basis"]


def test_preflight_writes_estimate_over_200_and_blocks_over_cap(led):
    # 60 images ~ 60*1558*60/1e6*150 = 841 JPY -> over 200 -> estimate row; daily cap 300 -> blocked
    with pytest.raises(cost_guard.CostLimit):
        cost_guard.preflight("test run", "gemini-3.1-flash-image", 0, 0, images=60, run_id="t")
    r = rows(led)
    assert any("estimate_before_run" in x["basis"] for x in r)


def test_small_run_passes_and_no_estimate_row(led):
    j = cost_guard.preflight("small", "gemini-3.1-flash-image", 0, 0, images=2, run_id="t")
    assert j < 200
    assert not os.path.exists(led)


def test_totals_ignore_estimates_and_cap_blocks_after_spend(led):
    for _ in range(3):
        cost_guard.record_call("gemini", "gemini-3.1-flash-image", 0, 400000, run_id="t")   # 400k tokens = $24 = 3600 JPY each
    with pytest.raises(cost_guard.CostLimit):
        cost_guard.check(1)
    os.environ["COST_OVERRIDE_APPROVED"] = "1"
    try:
        cost_guard.check(1)
    finally:
        del os.environ["COST_OVERRIDE_APPROVED"]


def test_costlog_schema_shared():
    assert costlog.KEYS[0] == "timestamp_utc" and "jpy_high" in costlog.KEYS and pricing.IMAGE_TOKENS_PER_IMAGE == 1558


def test_gemini_call_is_recorded_and_blocked_when_over_cap(led, monkeypatch):
    from studio import gemini
    monkeypatch.setenv("GEMINI_API_KEY", "x")

    class R:
        status_code = 200
        def json(self):
            return {"usageMetadata": {"promptTokenCount": 10, "candidatesTokenCount": 1558, "thoughtsTokenCount": 0},
                    "candidates": [{"content": {"parts": [{"inlineData": {"mimeType": "image/png", "data": "AAAA"}}]}}]}

    class S:
        def post(self, *a, **k):
            return R()
    gemini.generate_content("gemini-3.1-flash-image", {}, session=S())
    r = rows(led)
    assert len(r) == 1 and r[0]["images"] == "1" and r[0]["output_tokens_incl_thinking"] == "1558"
    for _ in range(3):
        cost_guard.record_call("gemini", "gemini-3.1-flash-image", 0, 400000, run_id="t")
    with pytest.raises(cost_guard.CostLimit):
        gemini.generate_content("gemini-3.1-flash-image", {}, session=S())
