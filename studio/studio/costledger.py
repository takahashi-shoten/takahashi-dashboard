"""Per-call cost ledger (PROTOCOL 9c): every API-calling script appends one row per call to the child's costs.csv, and STATUS finance = the ledger total.
basis: 実測 = token/image counts or cost lines printed by the run itself; 推定 = yen computed from a price that is NOT verified against the bill; 未特定 = amount unknown (listed, never summed).
Default file: docs/projects/beauty_sns/costs.csv (override with env COST_LEDGER). Usage from code: costledger.append(run_id=..., module=..., model=..., input_tokens=..., output_tokens=..., units=..., unit_kind=..., yen=..., price_basis=..., note=...)."""
import csv
import os
from datetime import datetime, timezone
from pathlib import Path

COLUMNS = ["date_utc", "run_id", "project", "module", "model", "input_tokens", "output_tokens", "units", "unit_kind", "est_yen", "token_basis", "price_basis", "status", "note"]
USD_JPY = 150.0   # repo-wide reference rate (CLAUDE.md); the actual bill uses its own rate


def default_path():
    return Path(os.environ.get("COST_LEDGER") or Path(__file__).resolve().parents[2] / "docs" / "projects" / "beauty_sns" / "costs.csv")


def append(path=None, **row):
    p = Path(path or default_path())
    row.setdefault("date_utc", datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M"))
    row.setdefault("project", "beauty_sns")
    new = not p.exists() or p.stat().st_size == 0
    with p.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        if new:
            w.writeheader()
        w.writerow({c: row.get(c, "") for c in COLUMNS})


def totals(path=None):
    """Sum of est_yen by status. 'unidentified' rows have no amount and are only counted."""
    p = Path(path or default_path())
    out, n_unid = {}, 0
    for r in csv.DictReader(p.open(encoding="utf-8")):
        if r["status"] == "未特定":
            n_unid += 1
            continue
        out[r["status"]] = out.get(r["status"], 0.0) + float(r["est_yen"] or 0)
    return out, n_unid
