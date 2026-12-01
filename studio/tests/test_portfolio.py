import json
import subprocess
from datetime import datetime, timedelta, timezone

from studio import portfolio as pf


def sh(cwd, *a):
    subprocess.run(a, cwd=cwd, check=True, capture_output=True)


def status(pid, hours_ago, now, **kw):
    s = dict(pf.STATUS_TEMPLATE, project=pid, updated_at=(now - timedelta(hours=hours_ago)).isoformat(), progress="x")
    s.update(kw)
    return s


def make_world(tmp_path, now):
    origin = tmp_path / "origin.git"
    sh(tmp_path, "git", "init", "--bare", "-b", "main", str(origin))
    work = tmp_path / "work"
    sh(tmp_path, "git", "clone", str(origin), str(work))
    for k, v in (("user.email", "t@example.invalid"), ("user.name", "t")):
        sh(work, "git", "config", k, v)
    (work / "README").write_text("x")
    sh(work, "git", "add", "-A"); sh(work, "git", "commit", "-m", "init"); sh(work, "git", "push", "origin", "main")

    def child(branch, pid, st):
        sh(work, "git", "checkout", "-q", "-B", branch, "main")
        d = work / "docs" / "projects" / pid
        d.mkdir(parents=True, exist_ok=True)
        if st is not None:
            (d / "STATUS.json").write_text(json.dumps(st))
        else:
            (d / "TASKS.md").write_text("t")
        sh(work, "git", "add", "-A"); sh(work, "git", "commit", "-m", f"{pid} work"); sh(work, "git", "push", "-q", "origin", branch)
    child("claude/ok", "okp", status("okp", 2, now, finance=dict(revenue_jpy=0, cost_jpy=700, profit_jpy=-700, basis="est"), approvals_needed=["publish video"]))
    child("claude/old", "oldp", status("oldp", 100, now))
    child("claude/none", "nonep", None)
    child("claude/bad", "badp", {"project": "badp"})
    child("claude/stray", "strayp", status("strayp", 1, now))
    sh(work, "git", "checkout", "-q", "main")
    reg = work / "docs" / "projects"
    reg.mkdir(parents=True, exist_ok=True)
    (reg / "REGISTRY.json").write_text(json.dumps({"projects": [
        dict(id="okp", name="OK", kind="child", branch="claude/ok", stale_hours=36, monthly_cap_jpy=500),
        dict(id="oldp", name="Old", kind="child", branch="claude/old", stale_hours=36),
        dict(id="nonep", name="None", kind="child", branch="claude/none"),
        dict(id="badp", name="Bad", kind="child", branch="claude/bad")]}))
    sh(work, "git", "fetch", "-q", "origin")
    return work


def test_collect_states_and_alerts(tmp_path):
    now = datetime.now(timezone.utc)
    work = make_world(tmp_path, now)
    pf.send(work, "okp", "do the thing")
    data = pf.collect(work, fetch=True, now=now)
    st = {r["id"]: r["state"] for r in data["rows"]}
    assert st == {"okp": "OK", "oldp": "STALE", "nonep": "MISSING", "badp": "INVALID", "strayp": "UNREGISTERED"}
    al = " | ".join(data["alerts"])
    assert "oldp: STALE" in al and "nonep: MISSING" in al and "badp: INVALID" in al and "strayp: UNREGISTERED" in al
    assert "okp: unacknowledged directives D-001" in al          # directive sent, not acked
    assert "okp: cost 700 exceeds its cap 500" in al              # per-project cap
    assert ("okp", "publish video") in data["approvals"]
    md = pf.render_md(data)
    assert "STALE" in md and "publish video" in md


def test_ack_clears_alert(tmp_path):
    now = datetime.now(timezone.utc)
    work = make_world(tmp_path, now)
    pf.send(work, "okp", "a")
    sh(work, "git", "checkout", "-q", "claude/ok")
    p = work / "docs" / "projects" / "okp" / "STATUS.json"
    s = json.loads(p.read_text()); s["acked_directives"] = ["D-001"]; p.write_text(json.dumps(s))
    sh(work, "git", "add", "-A"); sh(work, "git", "commit", "-m", "ack"); sh(work, "git", "push", "-q", "origin", "claude/ok")
    sh(work, "git", "checkout", "-q", "main")
    # directive file lives on main working tree (parent), keep it
    data = pf.collect(work, fetch=True, now=now)
    assert not [a for a in data["alerts"] if "unacknowledged" in a]


def test_new_project_registers_and_is_collected(tmp_path):
    work = make_world(tmp_path, datetime.now(timezone.utc))
    pf.new_project(work, "newp", "New project", "claude/new-")
    reg = json.loads((work / "docs/projects/REGISTRY.json").read_text())
    assert any(p["id"] == "newp" for p in reg["projects"])
    assert (work / "docs/projects/newp/STATUS.json").exists()


def test_validate():
    assert pf.validate({}) and "missing key: progress" in pf.validate({"project": "x"})
    ok = dict(pf.STATUS_TEMPLATE, project="x", updated_at="2026-12-01T10:00:00+09:00")
    assert pf.validate(ok) == []
