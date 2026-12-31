"""All samples here are synthetic. Tests never contact a service."""
import json
from datetime import datetime, timezone

import pytest
from studio import monthly, portfolio
from test_portfolio import make_world, sh

HEADER = "timestamp_utc,jpy_low,jpy_high,basis\n"


def test_jst_rollover_and_estimate_before_run():
    rows = HEADER + (
        "2025-12-31T14:59:59Z,50,60,x\n"
        "2025-12-31T15:00:00Z,1,2,x\n"
        "2026-01-01T00:00:00+09:00,40,50,estimate_before_run; model=x\n"
        "2026-01-31T14:59:59,0.2,3.3,x\n"
        "2026-01-31T15:00:00Z,100,200,x\n"
    )
    assert monthly.summarize(rows, "2026-01") == dict(
        low_jpy=1.2, high_jpy=5.3, priced=2, excluded=1, unknown=0, invalid=0)


def test_single_estimate_and_summary_row():
    report = monthly.aggregate({
        "one": "\ufeffdate_utc,est_yen\n2026-01-10T00:00,2.10\n2026-01-11,\n",
        "two": "日時UTC,推定円_低(推定),推定円_高(推定)\n2026-01-10,0.1,4\n合計,0.1,4\n",
    }, "2026-01")
    assert (report["low_jpy"], report["high_jpy"]) == (2.2, 6.1)
    assert report["projects"]["one"]["unknown"] == 1
    assert report["projects"]["two"]["invalid"] == 0
    assert "高側" in monthly.cap_warning(report, 6)
    assert "低側" in monthly.cap_warning(report, 2)
    assert monthly.cap_warning(report, 6.1) is None


@pytest.mark.parametrize("line", ["bad,1,2,x", "2026-01-01,0,NaN,x",
    "2026-01-01,-2,4,x", "2026-01-01,2,1,x", "2026-01-01,0,1,x,extra"])
def test_bad_data(line):
    row = monthly.summarize(HEADER + line, "2026-01")
    assert row["invalid"] == 1
    assert row["low_jpy"] is None


def test_unknown_is_not_zero():
    report = monthly.aggregate({"missing": None, "old": "other\n1",
                                "missing_price": HEADER + "2026-01-02,0,,no price\n",
                                "empty": HEADER}, "2026-01")
    assert report["high_jpy"] is None
    assert report["projects"]["missing_price"]["unknown"] == 1
    md = monthly.render(report)
    assert all(s in md for s in ("台帳を取得できず", "台帳の形式を確認", "対象明細なし", "未確定"))
    zero = monthly.summarize(HEADER + "2026-01-01,0,0,free", "2026-01")
    assert monthly.estimate_text(zero) == "0.00円"


def test_audit_uses_child_branch_ledger_and_preserves_raw_report(tmp_path, monkeypatch, capsys):
    now = datetime(2026, 1, 10, tzinfo=timezone.utc)
    root = make_world(tmp_path, now)
    sh(root, "git", "checkout", "-q", "claude/ok")
    d = root / "docs/projects/okp"
    (d / "costs.csv").write_text(HEADER + "2025-12-10,600,650,x\n2026-01-02,100,200,x\n")
    sh(root, "git", "add", "docs/projects/okp/costs.csv")
    sh(root, "git", "commit", "-qm", "test ledger")
    sh(root, "git", "push", "-q", "origin", "claude/ok")
    sh(root, "git", "checkout", "-q", "main")
    data = portfolio.collect(root, fetch=False, now=now)
    assert data["total_cost_jpy"] == 700
    assert data["monthly_estimate"]["low_jpy"] == 100
    assert not any("okp:" in a for a in data["alerts"])
    report = portfolio.render_md(data)
    assert "純利益は未確定" in report and "0（未照合）" in report
    assert "月次費用は未集計" in portfolio.render_md({k: v for k, v in data.items() if k != "monthly_estimate"})
    json.dumps(data, allow_nan=False)
    monkeypatch.chdir(root)
    assert portfolio.main(["portfolio", "audit"]) == 0
    assert "従量費推計" in capsys.readouterr().out
    assert not list((root / "docs/projects").glob("PORTFOLIO.*"))
