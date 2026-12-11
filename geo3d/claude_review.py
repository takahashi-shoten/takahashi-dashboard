"""Independent (different vendor) fact check of a G-script with Claude + web search. Usage: claude_review.py SCRIPT.json OUT.json"""
import json, os, re, sys
import anthropic
sys.path.insert(0, os.path.dirname(__file__))
from script_gen import REVIEW, usd
MODEL = os.environ.get("GEO3D_MODEL", "claude-sonnet-5-5")
def main(sp, out):
    script = json.load(open(sp)); c = anthropic.Anthropic(); msgs = [{"role": "user", "content": json.dumps({"script": script}, ensure_ascii=False)}]; tin = tout = ws = 0; resp = None
    for _ in range(6):
        resp = c.beta.messages.create(model=MODEL, max_tokens=14000, betas=["server-side-fallback-2026-07-01"], fallbacks="default", thinking={"type": "adaptive"},
            output_config={"effort": "medium"}, tools=[{"type": "web_search_20260209", "name": "web_search", "max_uses": 15}], system=REVIEW, messages=msgs)
        tin += resp.usage.input_tokens; tout += resp.usage.output_tokens
        st = getattr(resp.usage, "server_tool_use", None); ws += int(getattr(st, "web_search_requests", 0) or 0) if st else 0
        if resp.stop_reason != "pause_turn": break
        msgs = msgs + [{"role": "assistant", "content": resp.content}]
    text = "".join(x.text for x in resp.content if x.type == "text"); m = re.search(r"\{.*\}", text, re.S)
    try: rv = json.loads(m.group(0)) if m else {"verdict": "revise", "issues": ["no JSON"], "raw": text[:2500]}
    except Exception: rv = {"verdict": "revise", "issues": ["bad JSON"], "raw": text[:2500]}
    rv["_usage"] = {"model": MODEL, "in": tin, "out": tout, "web_searches": ws, "usd_tokens_only": round(usd(MODEL, tin, tout), 4), "stop": resp.stop_reason}
    json.dump(rv, open(out, "w"), ensure_ascii=False, indent=1); print(json.dumps(rv["_usage"]), rv.get("verdict"))
if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
# retrigger 1796428281
