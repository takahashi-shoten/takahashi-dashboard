"""Cost ledger helpers (PROTOCOL 9c): record every API call, estimate before big runs, enforce daily/monthly caps.
Ledger = docs/projects/<project>/costs.csv (schema: costlog.KEYS). Env: COST_PROJECT (default youtube_quiet), COST_LEDGER (path override), COST_RUN_ID, COST_OVERRIDE_APPROVED=1 (only with owner approval)."""
import csv
import datetime
import json
import os
from pathlib import Path

from . import costlog, pricing

REPO = Path(__file__).resolve().parents[2]


class CostLimit(RuntimeError):
    pass


def project():
    return os.environ.get("COST_PROJECT", "youtube_quiet")


def ledger_path():
    return Path(os.environ.get("COST_LEDGER") or REPO / "docs" / "projects" / project() / "costs.csv")


def caps():
    f = ledger_path().parent / "COST_CAPS.json"
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        return {"monthly_jpy": 5000, "daily_jpy": 1000}


def _rows(path=None):
    p = Path(path or ledger_path())
    if not p.exists():
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _num(x):
    try:
        return float(x)
    except Exception:
        return 0.0


def totals(path=None, now=None):
    """(month_jpy_high, day_jpy_high) from the ledger (upper bound; estimates written before runs are excluded to avoid double counting)."""
    now = now or datetime.datetime.utcnow()
    mo, da = 0.0, 0.0
    for r in _rows(path):
        if "estimate_before_run" in (r.get("basis") or ""):
            continue
        ts = (r.get("timestamp_utc") or "")[:10]
        v = _num(r.get("jpy_high"))
        if ts[:7] == now.strftime("%Y-%m"):
            mo += v
        if ts == now.strftime("%Y-%m-%d"):
            da += v
    return round(mo, 1), round(da, 1)


def check(projected_jpy, path=None, now=None):
    """Raise CostLimit if the projected spend would pass the monthly/daily cap (unless COST_OVERRIDE_APPROVED=1)."""
    c = caps(); mo, da = totals(path, now)
    if os.environ.get("COST_OVERRIDE_APPROVED") == "1":
        return mo, da
    if mo + projected_jpy > c["monthly_jpy"]:
        raise CostLimit(f"monthly cap {c['monthly_jpy']} JPY: ledger {mo} + projected {projected_jpy:.0f}")
    if da + projected_jpy > c["daily_jpy"]:
        raise CostLimit(f"daily cap {c['daily_jpy']} JPY: ledger {da} + projected {projected_jpy:.0f}")
    return mo, da


def _write(path, provider, model, purpose, run_id, tin, tout, images, lo, hi, basis, source=""):
    new = not Path(path).exists()
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, costlog.KEYS)
        if new:
            w.writeheader()
        w.writerow(dict(timestamp_utc=datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z", project=project(), provider=provider, model=model, purpose=purpose, run_id=run_id,
                        input_tokens=tin, output_tokens_incl_thinking=tout, images=images, jpy_low=lo, jpy_high=hi, basis=basis, source=source))


def preflight(purpose, model, est_input_tokens, est_output_tokens, images=0, run_id=None, path=None, threshold_jpy=200):
    """Estimate before a run. Writes an 'estimate_before_run' row (always when >threshold) and enforces the caps. Returns projected JPY (upper bound)."""
    path = path or ledger_path()
    if images and not est_output_tokens:
        est_output_tokens = images * pricing.IMAGE_TOKENS_PER_IMAGE
    jpy, conf = pricing.jpy(model, est_input_tokens, est_output_tokens)
    if jpy > threshold_jpy:
        _write(path, "gemini", model, "見積(実行前): " + purpose, run_id or os.environ.get("COST_RUN_ID", ""), est_input_tokens, est_output_tokens, images, 0, jpy,
               "estimate_before_run; price=" + conf, pricing.PAGE)
    check(jpy, path)
    return jpy


def record_call(provider, model, input_tokens, output_tokens, purpose="", images=0, run_id=None, path=None):
    """Append one row for one API call (tokens measured; price per pricing.py: official→low=high, assumed_upper→low=0, high=upper bound)."""
    path = path or ledger_path()
    jpy, conf = pricing.jpy(model, input_tokens, output_tokens)
    lo = jpy if conf in ("official_search", "repo_cached") else 0
    _write(path, provider, model, purpose or os.environ.get("COST_PURPOSE", ""), run_id or os.environ.get("COST_RUN_ID", ""), input_tokens, output_tokens, images, lo, jpy,
           f"tokens=measured; price={conf}", pricing.PAGE)
