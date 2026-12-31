"""Read-only monthly estimates. Blank amounts stay unknown, even when other rows have prices."""
import csv
import io
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation

JST = timezone(timedelta(hours=9))
# Timestamps without an offset are UTC as stated by the column names.
FORMATS = (
    ("timestamp_utc", "jpy_low", "jpy_high"),
    ("date_utc", "est_yen", "est_yen"),
    ("日時UTC", "推定円_低(推定)", "推定円_高(推定)"),
)


def amount(value):
    n = Decimal(value or "")
    if not n.is_finite() or n < 0 or n.adjusted() > 25:
        raise ValueError("invalid amount")
    return n


def summarize(text, month):
    """Return subtotals for priced rows, never a bill or a spend authorization."""
    reader = csv.DictReader(io.StringIO(text.lstrip("\ufeff"), newline=""), strict=True)
    fields = reader.fieldnames or []
    layout = next((fmt for fmt in FORMATS if set(fmt) <= set(fields)), None)
    if not layout or len(fields) != len(set(fields)):
        raise ValueError("unsupported ledger columns")
    date_key, low_key, high_key = layout
    low = high = Decimal(0)
    priced = unknown = invalid = excluded = 0
    for row in reader:
        raw = (row[date_key] or "").strip()
        if date_key == "日時UTC" and raw == "合計":
            continue
        try:
            stamp = datetime.fromisoformat(raw.replace("Z", "+00:00"))
            if stamp.tzinfo is None:
                stamp = stamp.replace(tzinfo=timezone.utc)
            if stamp.astimezone(JST).strftime("%Y-%m") != month:
                continue
        except (ValueError, OverflowError):
            invalid += 1
            continue
        if "estimate_before_run" in (row.get("basis") or ""):
            excluded += 1
            continue
        if None in row or None in row.values():
            invalid += 1
            continue
        if not row[low_key].strip() or not row[high_key].strip():
            unknown += 1
            continue
        try:
            lo, hi = amount(row[low_key]), amount(row[high_key])
            if hi < lo:
                raise ValueError("inverted range")
        except (ValueError, InvalidOperation):
            invalid += 1
            continue
        low += lo
        high += hi
        priced += 1
    return dict(priced=priced, unknown=unknown, invalid=invalid, excluded=excluded,
                low_jpy=float(low) if priced else None,
                high_jpy=float(high) if priced else None)


def aggregate(ledgers, month):
    """ledgers maps child project IDs to CSV text or None if unavailable."""
    projects = {}
    for key, text in ledgers.items():
        if text is None:
            projects[key] = {"error": "台帳を取得できず"}
            continue
        try:
            projects[key] = summarize(text, month)
        except (ValueError, csv.Error):
            projects[key] = {"error": "台帳の形式を確認"}
    priced = [s for s in projects.values() if s.get("priced")]
    result = dict(month=month, projects=projects)
    for name in ("low_jpy", "high_jpy"):
        result[name] = float(sum(Decimal(str(s[name])) for s in priced)) if priced else None
    return result


def estimate_text(s):
    if s.get("error"):
        return s["error"]
    if s.get("low_jpy") is None:
        return "金額不明" if s.get("unknown") or s.get("invalid") else "対象明細なし"
    low, high = s["low_jpy"], s["high_jpy"]
    return f"{low:,.2f}円" if low == high else f"{low:,.2f}〜{high:,.2f}円"


def cap_warning(s, cap):
    if cap is None or s.get("high_jpy") is None:
        return None
    if s["low_jpy"] > cap:
        return f"低側推計でも月上限 {cap:,} 円超過"
    if s["high_jpy"] > cap:
        return f"高側推計が月上限 {cap:,} 円超過"
    return None


def render(s):
    lines = [f"## {s['month']} の従量費推計（日本時間）", "",
             "事業 | 金額がある行の小計 | 集計行 | 金額不明 | 形式要確認 | 事前見積除外",
             "---|---:|---:|---:|---:|---:"]
    for key, row in s["projects"].items():
        counts = " | ".join(str(row.get(k, "—")) for k in ("priced", "unknown", "invalid", "excluded"))
        lines.append(f"{key} | {estimate_text(row)} | {counts}")
    total = estimate_text(s) if s.get("low_jpy") is not None else "未確定"
    lines += ["", f"金額のある明細の合計は {total}。請求額と予算残額は未確定。",
              "各担当の費用台帳のみを使用。単一の推計値は両側に同額を加算。欠損や未記帳分があり得るため、高側の金額も支出の上限を保証しない。"]
    return "\n".join(lines)
