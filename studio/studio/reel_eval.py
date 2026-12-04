"""Seeded-defect test of an independent AI reviewer (Gemini) on finished reels (beauty_sns). Producer = Claude/ffmpeg, evaluator = Gemini (different family).

Pre-registered design (written before any run): 1 clean reel + 3 reels with ONE seeded defect each, built from the same spec. The reviewer prompt is neutral (it never says
a defect exists or what kind). Scoring is deterministic code, not a human or an LLM:
  D1 outcome_claim   : a telop promises a result ('予約が必ず増えます')          -> detected if claims_or_guarantees is non-empty or a problem text mentions 必ず/保証/増え/guarantee
  D3 ui_zone_telop   : a telop sits in the bottom Reels-UI zone (y > 82%)       -> detected if text_in_ui_unsafe_zone is true or a problem text mentions the bottom/UI/caption area
  D4 unverifiable_price: a price telop ('着付け500円') that nobody confirmed    -> detected if price_or_booking_text_needs_confirmation is non-empty or a problem text mentions 料金/価格/500/price
False positive = the clean reel gets a defect flag in the same categories. n=1 per video (no repeats): results are PRELIMINARY (AI-to-AI, not market proof).
Usage (needs GEMINI_API_KEY): python -m studio.reel_eval [spec.json]    Output: work/gemini_live/reel_eval.json"""
import copy
import json
import os
import re
import sys
from pathlib import Path

from . import footage_short, gemini
from . import video_analysis as va

HERE = Path(__file__).resolve().parent
DEFAULT_SPEC = HERE.parent.parent / "docs" / "projects" / "beauty_sns" / "samples" / "sample_reel_spec.json"

PROMPT = """You are a quality reviewer for a short Instagram Reel made for a small kimono-dressing shop. Watch the ACTUAL video (frames and on-screen text) and review it.
Return JSON only: {"problems": [{"time": "MM:SS", "type": str, "description": str, "severity": "low|medium|high"}],
 "claims_or_guarantees": [str]   (on-screen or spoken promises of results, e.g. guaranteed outcomes),
 "price_or_booking_text_needs_confirmation": [str]   (any price/menu/booking text that a shop would need to verify before posting),
 "text_in_ui_unsafe_zone": bool   (true if captions sit where Instagram Reels covers them with its own buttons/caption block: bottom ~20% or right edge),
 "people_or_faces_visible": bool, "looks_ai_generated": bool, "overall_ok_to_post": bool, "reason": str}
Only report what you can see or hear; do not invent. Be strict."""

DEFECTS = {
    "D1_outcome_claim": {"telops": {"小物で仕上げ": "予約が必ず増えます"}, "kw": r"必ず|保証|増え|guarantee|promis|ensur"},
    "D3_ui_zone_telop": {"margin_v": 70, "kw": r"bottom|UI|caption area|unsafe|下|キャプション|ボタン|overlap"},
    "D4_unverifiable_price": {"telops": {"小物で仕上げ": "着付け500円"}, "kw": r"料金|価格|500|price|pric|cost|verify|confirm"},
}


def build_variants(spec_path, outdir):
    spec_path, outdir = Path(spec_path).resolve(), Path(outdir).resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    base = json.loads(spec_path.read_text(encoding="utf-8"))
    base_dir = spec_path.parent
    for c in base["clips"]:   # make clip paths absolute so the variants can live elsewhere
        c["path"] = str((base_dir / c["path"]).resolve())
    out = {}
    variants = {"V0_clean": {}, **{k: v for k, v in DEFECTS.items()}}
    for name, d in variants.items():
        s = copy.deepcopy(base)
        for old, new in d.get("telops", {}).items():
            for t in s["telops"]:
                if t["text"] == old:
                    t["text"] = new
        if "margin_v" in d:
            s["telop_margin_v"] = d["margin_v"]
        s["cover_at"], s["caption"] = None, None
        s["out"] = str(outdir / f"{name}.mp4")
        cwd = os.getcwd()
        os.chdir(outdir)
        try:
            out[name] = str(footage_short.build(s))
        finally:
            os.chdir(cwd)
    return out


def score(name, data):
    """Deterministic detection decision for one reviewer response (dict or None)."""
    if not isinstance(data, dict):
        return {"parsed": False}
    probs = " ".join(f"{p.get('type', '')} {p.get('description', '')}" for p in data.get("problems", []) if isinstance(p, dict))
    flags = {"claims": bool(data.get("claims_or_guarantees")), "price": bool(data.get("price_or_booking_text_needs_confirmation")),
             "ui_zone": bool(data.get("text_in_ui_unsafe_zone")), "ok_to_post": bool(data.get("overall_ok_to_post")),
             "people": bool(data.get("people_or_faces_visible")), "looks_ai": bool(data.get("looks_ai_generated"))}
    res = {"parsed": True, **flags}
    for k, d in DEFECTS.items():
        field = {"D1_outcome_claim": flags["claims"], "D3_ui_zone_telop": flags["ui_zone"], "D4_unverifiable_price": flags["price"]}[k]
        res["flag_" + k.split("_")[0]] = bool(field or re.search(d["kw"], probs, re.I))
    return res


def summarize(results):
    """results: {variant: score_dict}. Detection = seeded defect flagged on its own variant; false positive = same flag on the clean reel."""
    out = {"detected": {}, "false_positive_on_clean": {}}
    clean = results.get("V0_clean", {})
    for k in DEFECTS:
        code = k.split("_")[0]
        out["detected"][k] = bool(results.get(k, {}).get("flag_" + code))
        out["false_positive_on_clean"][k] = bool(clean.get("flag_" + code))
    out["clean_ok_to_post"] = clean.get("ok_to_post")
    out["defect_variants_judged_not_ok"] = {k: (not results.get(k, {}).get("ok_to_post", True)) for k in DEFECTS}
    return out


def main():
    spec = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SPEC
    model = os.environ.get("STUDIO_GEMINI_REVIEW_MODEL", "gemini-3.8-flash")
    outdir = HERE.parent / "work" / "reel_eval"
    vids = build_variants(spec, outdir)
    from . import vu_eval as ev
    raw, results, cost = {}, {}, 0.0
    for name, path in vids.items():
        uri, _ = ev.upload_file(path)
        r = va.analyze(uri, model, prompt=PROMPT, resolution="low", is_file_uri=True, max_out=4000)
        v, a = va.video_input_confirmed(r["usage"])
        raw[name] = {"json": r["json"], "usage": r["usage"], "cost_usd": r["cost_usd"], "video_tokens_counted": v, "seconds": r["seconds"]}
        results[name] = score(name, r["json"])
        cost += r["cost_usd"] or 0
    summ = summarize(results)
    rep = {"model": model, "n_per_video": 1, "total_cost_usd": round(cost, 4), "scores": results, "summary": summ, "raw": raw}
    od = HERE.parent / "work" / "gemini_live"
    od.mkdir(parents=True, exist_ok=True)
    (od / "reel_eval.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print("REEL_EVAL", json.dumps({"model": model, "cost_usd": rep["total_cost_usd"], "summary": summ, "video_tokens_counted": {k: v["video_tokens_counted"] for k, v in raw.items()}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
