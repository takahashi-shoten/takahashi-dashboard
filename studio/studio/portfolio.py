"""Portfolio manager: collect the common STATUS.json of every child project, detect stale/missing/invalid reports, aggregate cost/revenue/approvals, and pass directives down.
No API calls, no secrets. Reads git branches only (works in a Claude session and in GitHub Actions with fetch-depth 0).
Usage (from the repo root or studio/):
  python -m studio.portfolio audit              # local refs only, print monthly estimates without writing files
  python -m studio.portfolio collect            # fetch, read every project's STATUS.json from its branch, write docs/projects/PORTFOLIO.{md,json}
  python -m studio.portfolio send ID "text"     # append a numbered directive to docs/projects/ID/INBOX_FROM_PARENT.md (children ack it in STATUS.json)
  python -m studio.portfolio new ID "name" BRANCHPREFIX   # scaffold docs/projects/ID/ (README, TASKS, STATUS.json, INBOX) and register it
Registry: docs/projects/REGISTRY.json. Unregistered projects are still discovered (any origin/claude/* branch that holds docs/projects/*/STATUS.json) and flagged UNREGISTERED.
Status vocabulary for a project: OK / STALE (report older than stale_hours) / MISSING (no STATUS.json) / INVALID (required keys absent) / UNREGISTERED. Branch activity (last commit) is reported separately from the self-reported time.
"""
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import monthly

REQUIRED = ["project", "updated_at", "progress", "achievements_since_last", "market_results", "finance", "technical_issues",
            "failures_and_fixes", "in_progress", "next_actions", "approvals_needed", "acked_directives"]
FINANCE_KEYS = ["revenue_jpy", "cost_jpy", "profit_jpy", "basis"]
DEFAULT_STALE_HOURS = 36
MONTHLY_BUDGET_JPY = 30000
JST = monthly.JST


def repo_root():
    return Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip())


def git(root, *args, check=False):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=check)


def parse_time(s):
    if not s:
        return None
    try:
        d = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=JST)
    except ValueError:
        return None


def validate(status):
    """Return a list of problems (empty = valid)."""
    if not isinstance(status, dict):
        return ["not an object"]
    probs = [f"missing key: {k}" for k in REQUIRED if k not in status]
    fin = status.get("finance")
    if isinstance(fin, dict):
        probs += [f"finance missing: {k}" for k in FINANCE_KEYS if k not in fin]
    elif "finance" in status:
        probs.append("finance is not an object")
    if "updated_at" in status and parse_time(status["updated_at"]) is None:
        probs.append("updated_at is not an ISO time")
    return probs


def classify(status, problems, now, stale_hours, registered=True):
    if status is None:
        return "MISSING"
    if problems:
        return "INVALID"
    t = parse_time(status.get("updated_at"))
    if t is not None and now - t > timedelta(hours=stale_hours):
        return "STALE"
    return "OK" if registered else "UNREGISTERED"


def load_registry(root):
    p = root / "docs" / "projects" / "REGISTRY.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"projects": []}


def discover(root):
    """origin/claude/* branches that hold docs/projects/*/STATUS.json -> {project_id: branch}."""
    found = {}
    refs = git(root, "for-each-ref", "--format=%(refname:short)", "refs/remotes/origin/claude/").stdout.split()
    for ref in refs:
        for line in git(root, "ls-tree", "-r", "--name-only", ref, "docs/projects").stdout.splitlines():
            m = re.fullmatch(r"docs/projects/([^/]+)/STATUS\.json", line)
            if m:
                found.setdefault(m.group(1), []).append(ref.replace("origin/", "", 1))
    return found


def branch_by_prefix(root, prefix):
    """Newest origin branch whose name starts with prefix ('' if none)."""
    r = git(root, "for-each-ref", "--sort=-committerdate", "--format=%(refname:short)", "refs/remotes/origin/")
    for ref in r.stdout.split():
        b = ref.replace("origin/", "", 1)
        if prefix and b.startswith(prefix):
            return b
    return ""


def read_status(root, branch, path):
    r = git(root, "show", f"origin/{branch}:{path}")
    if r.returncode != 0:
        return None, ["no file"]
    try:
        return json.loads(r.stdout), []
    except ValueError as e:
        return {}, [f"json error: {e}"]


def branch_activity(root, branch):
    r = git(root, "log", "-1", "--format=%cI|%s", f"origin/{branch}")
    if r.returncode != 0 or "|" not in r.stdout:
        return None, ""
    t, subj = r.stdout.strip().split("|", 1)
    return parse_time(t), subj[:80]


def own_status(root):
    """The parent's own STATUS.json on the working tree."""
    p = root / "docs" / "projects" / "parent" / "STATUS.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def pending_directives(root, pid):
    p = root / "docs" / "projects" / pid / "INBOX_FROM_PARENT.md"
    return re.findall(r"^## (D-\d+)", p.read_text(encoding="utf-8"), re.M) if p.exists() else []


def collect(root=None, fetch=True, now=None):
    root = root or repo_root()
    now = now or datetime.now(timezone.utc)
    fetch_failed = fetch and git(root, "fetch", "--quiet", "origin").returncode != 0
    reg = load_registry(root)["projects"]
    found = discover(root)
    rows, seen = [], set()
    parent_branches = {p.get("branch") for p in reg if p.get("kind") == "parent"}
    for p in reg:
        pid = p["id"]
        seen.add(pid)
        if p.get("kind") == "parent":
            status = own_status(root)
            branch = p.get("branch", "")
            probs = validate(status) if status else []
        else:
            pref = p.get("branch_prefix", "")
            cands = [b for b in found.get(pid, []) if b not in parent_branches]
            branch = p.get("branch") or next((b for b in cands if pref and b.startswith(pref)), "") or (cands[0] if cands else "") or (branch_by_prefix(root, p.get("branch_prefix", "")) if p.get("branch_prefix") else "")
            path = p.get("status_path") or f"docs/projects/{pid}/STATUS.json"
            status, probs = read_status(root, branch, path) if branch else (None, ["no branch"])
            if status is None:
                probs = []
            elif not probs:
                probs = validate(status)
        state = classify(status, probs if status is not None else [], now, p.get("stale_hours", DEFAULT_STALE_HOURS))
        act, subj = branch_activity(root, branch) if branch and p.get("kind") != "parent" else (None, "")
        unacked = [d for d in pending_directives(root, pid) if d not in ((status or {}).get("acked_directives") or [])]
        rows.append(dict(id=pid, name=p.get("name", pid), branch=branch, session_id=p.get("session_id", ""), state=state, problems=probs,
                         status=status, branch_last_commit=act.isoformat() if act else None, branch_last_subject=subj, unacked_directives=unacked,
                         monthly_cap_jpy=p.get("monthly_cap_jpy")))
    for pid, branches in found.items():
        if pid in seen or pid == "parent":
            continue
        status, probs = read_status(root, branches[0], f"docs/projects/{pid}/STATUS.json")
        problems = probs or validate(status)
        rows.append(dict(id=pid, name=pid, branch=branches[0], session_id="", state="UNREGISTERED" if not problems else "INVALID", problems=problems,
                         status=status, branch_last_commit=None, branch_last_subject="", unacked_directives=[], monthly_cap_jpy=None))
    alerts = ["Git fetch failed. Using cached refs."] if fetch_failed else []
    for r in rows:
        if r["state"] in ("STALE", "MISSING", "INVALID", "UNREGISTERED"):
            alerts.append(f"{r['id']}: {r['state']} {('; '.join(r['problems']))[:120]}")
        if r["state"] == "OK" and r["branch_last_commit"]:
            ct, ut = parse_time(r["branch_last_commit"]), parse_time((r["status"] or {}).get("updated_at"))
            if ct and ut and ut - ct > timedelta(hours=24):
                alerts.append(f"{r['id']}: report newer than any commit by >24h (report not backed by pushed work?)")
        ut_ = parse_time((r["status"] or {}).get("updated_at"))
        if ut_ and ut_ - now > timedelta(minutes=30):
            alerts.append(f"{r['id']}: updated_at is in the future ({ut_.isoformat()}) - report time not trustworthy")
        if r["unacked_directives"]:
            alerts.append(f"{r['id']}: unacknowledged directives {', '.join(r['unacked_directives'])}")
    total_cost = sum((r["status"] or {}).get("finance", {}).get("cost_jpy") or 0 for r in rows if r["status"])
    # STATUS.finance costs can span several months. Compare only dated entries to limits.
    ledgers = {}
    for row in rows:
        pid = row["id"]
        if pid == "parent":
            continue
        ref = row["branch"]
        ledger = git(root, "show", f"origin/{ref}:docs/projects/{pid}/costs.csv") if ref else None
        ledgers[pid] = ledger.stdout if ledger and ledger.returncode == 0 else None
    month = monthly.aggregate(ledgers, now.astimezone(JST).strftime("%Y-%m"))
    warning = monthly.cap_warning(month, MONTHLY_BUDGET_JPY)
    if warning:
        alerts.append(warning)
    for row in rows:
        pid, cap = row["id"], row["monthly_cap_jpy"]
        if pid not in ledgers:
            continue
        summary = month["projects"][pid]
        if summary.get("error") or summary.get("unknown") or summary.get("invalid"):
            alerts.append(f"{pid}: 月次費用の明細に未確認項目あり")
        warning = monthly.cap_warning(summary, cap)
        if warning:
            alerts.append(f"{pid}: {warning}")
        elif summary.get("error"):
            cost = (row["status"] or {}).get("finance", {}).get("cost_jpy")
            if cap is not None and isinstance(cost, (int, float)) and cost > cap:
                alerts.append(f"{pid}: cost {cost} exceeds its cap {cap} (申告額、対象月未確認)")
    approvals = [(r["id"], a) for r in rows for a in ((r["status"] or {}).get("approvals_needed") or [])]
    return dict(generated_at=now.astimezone(JST).isoformat(), rows=rows, alerts=alerts, approvals=approvals, total_cost_jpy=total_cost, monthly_estimate=month)


def render_md(data):
    summary = data.get("monthly_estimate")
    L = [f"# ポートフォリオ状況(自動生成 {data['generated_at']}。`python -m studio.portfolio collect`)",
         "状態: OK=期限内の有効な報告 / STALE=報告が古い / MISSING=報告なし / INVALID=必須項目欠落 / UNREGISTERED=未登録だが発見。**報告は、各プロジェクト自身の申告(測定値/推定/未確認の区別は各報告に従う)。親の評価・判断は `PORTFOLIO_REVIEW.md`。**", "",
         "| プロジェクト | 状態 | 報告の最終更新 | 最後のコミット | 現在の作業 | 次の作業 | 申告費用(期間混在) | 申告売上(円) | 承認待ち |", "|---|---|---|---|---|---|---|---|---|"]
    for r in data["rows"]:
        s = r["status"] or {}
        f = s.get("finance") or {}
        sales = f.get("revenue_jpy")
        if sales is None:
            sales = "未確認"
        elif f.get("revenue_verified") is not True:
            sales = f"{sales}（未照合）"
        L.append("| {} | **{}** | {} | {} | {} | {} | {} | {} | {} |".format(
            r["name"], r["state"], s.get("updated_at", "—"), (r["branch_last_commit"] or "—")[:16], "; ".join(s.get("in_progress") or [])[:80] or "—",
            "; ".join(s.get("next_actions") or [])[:80] or "—", f.get("cost_jpy", "—"), sales, len(s.get("approvals_needed") or [])))
    L += ["", "購入記録と請求の照合が済むまで、純利益は未確定。", "",
          monthly.render(summary) if summary else "月次費用は未集計。", "", "## 警告(自動検知)"]
    L += [f"- {a}" for a in data["alerts"]] or ["- なし"]
    L += ["", "## オーナーの承認が必要な事項(各プロジェクトの申告)"]
    L += [f"- [{pid}] {a}" for pid, a in data["approvals"]] or ["- なし"]
    return "\n".join(L) + "\n"


def next_directive_id(root, pid):
    p = root / "docs" / "projects" / pid / "INBOX_FROM_PARENT.md"
    n = max([int(x[2:]) for x in re.findall(r"^## (D-\d+)", p.read_text(encoding="utf-8"), re.M)] or [0]) if p.exists() else 0
    return f"D-{n + 1:03d}"


def send(root, pid, text, now=None):
    now = now or datetime.now(JST)
    d = root / "docs" / "projects" / pid
    d.mkdir(parents=True, exist_ok=True)
    p = d / "INBOX_FROM_PARENT.md"
    if not p.exists():
        p.write_text(f"# 親(経営本部)からの指示(新しいものを下に追記。子は、実行したら STATUS.json の acked_directives に ID を書く)\n", encoding="utf-8")
    did = next_directive_id(root, pid)
    with open(p, "a", encoding="utf-8") as f:
        f.write(f"\n## {did} ({now.isoformat(timespec='minutes')})\n{text}\n")
    return did


STATUS_TEMPLATE = {
    "project": "", "updated_at": "", "report_by": "", "progress": "", "achievements_since_last": [], "market_results": [],
    "finance": {"revenue_jpy": 0, "cost_jpy": 0, "profit_jpy": 0, "basis": "実測/推定/未確認を明記"}, "technical_issues": [],
    "failures_and_fixes": [], "in_progress": [], "next_actions": [], "approvals_needed": [], "acked_directives": []}


def new_project(root, pid, name, branch_prefix, session_id="", monthly_cap_jpy=None):
    d = root / "docs" / "projects" / pid
    d.mkdir(parents=True, exist_ok=True)
    st = dict(STATUS_TEMPLATE, project=pid)
    if not (d / "STATUS.json").exists():
        (d / "STATUS.json").write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
    for fn, body in (("README.md", f"# {name}\n(引き継ぎ資料。親が作成。目的・現在地・資産・承認事項を書く)\n"), ("TASKS.md", f"# {name} の作業管理\n")):
        if not (d / fn).exists():
            (d / fn).write_text(body, encoding="utf-8")
    reg = load_registry(root)
    if not any(p["id"] == pid for p in reg["projects"]):
        reg["projects"].append(dict(id=pid, name=name, kind="child", branch="", branch_prefix=branch_prefix, session_id=session_id,
                                    status_path=f"docs/projects/{pid}/STATUS.json", stale_hours=DEFAULT_STALE_HOURS, monthly_cap_jpy=monthly_cap_jpy))
        (root / "docs" / "projects" / "REGISTRY.json").write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    return d


def main(argv):
    root = repo_root()
    cmd = argv[1] if len(argv) > 1 else "collect"
    if cmd == "audit":
        # Avoid lazy network reads when running on a partial clone.
        import os
        previous = os.environ.get("GIT_NO_LAZY_FETCH")
        os.environ["GIT_NO_LAZY_FETCH"] = "1"
        try:
            data = collect(root, fetch=False)
        finally:
            if previous is None:
                os.environ.pop("GIT_NO_LAZY_FETCH", None)
            else:
                os.environ["GIT_NO_LAZY_FETCH"] = previous
        print(monthly.render(data["monthly_estimate"]))
        for alert in data["alerts"]:
            print(f"- {alert}")
    elif cmd == "collect":
        data = collect(root)
        out = root / "docs" / "projects"
        (out / "PORTFOLIO.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        (out / "PORTFOLIO.md").write_text(render_md(data), encoding="utf-8")
        print(render_md(data))
    elif cmd == "send":
        print(send(root, argv[2], argv[3]))
    elif cmd == "new":
        print(new_project(root, argv[2], argv[3], argv[4], *(argv[5:6] or [""])))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
