"""Gemini video+audio analysis of selected videos for editing/BGM/hook principles. Cost-guarded. Usage: run_analysis.py LIST.json OUTDIR MODEL MAX_USD
Only results where the API counted VIDEO and AUDIO input tokens are labelled 'analysed'."""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "studio"))
from studio import video_analysis as VA
PROMPT = """この動画の実際の映像と音声を分析し、JSONのみで返す。観察した事実(observed)とAIの解釈(interpretation)を必ず分ける。見えない・聞こえないことは not_observable に書く。推測の数値には confidence(0-1)を付ける。
{"video": {"duration_mmss": str, "format": str(縦/横, 解説/アニメ/実写等)},
 "cuts": {"estimated_total_visual_changes": int, "per_minute_counts": [int...](1分ごとの映像切替・大きな画面変化の概算数), "typical_interval_sec_median_est": number, "longest_static_or_same_scene_sec_est": number, "change_types_observed": [str](カット/ズーム/パン/図の出現/字幕切替/地図の切替等), "confidence": number},
 "hook_first_30s": [{"t": "MM:SS", "observed": str(何が映り何が語られるか。短い引用は15語以内), "interpretation": str}],
 "bgm": {"present": bool, "genre": str, "tempo_bpm_est": number|null, "instrumentation": str, "volume_vs_narration": str(例: ナレーションよりかなり小さい/同程度), "volume_ratio_db_est": number|null, "confidence": number,
   "dynamics_timeline": [{"t": "MM:SS", "intensity_0_10": number, "note": str}](30秒前後ごと), "climax_time": "MM:SS"|null, "climax_description": str, "buildup_style": str(山場へどう立ち上がるか), "ends_how": str},
 "sfx": {"present": bool, "types_and_timing": [str]},
 "narration": {"speed_est_chars_per_sec": number|null, "speed_label": str, "pauses_style": str, "voice_type": str(人間/合成等)},
 "on_screen": {"subtitles_style": str, "diagrams_maps_how_introduced": str, "numbers_or_counters": str},
 "visual_style": {"rendering_look": str(3D/2D/実写/CG等、質感・色調・照明・被写界深度)、"camera_moves": [str], "color_palette": str, "typography_and_text_animation": str, "transitions_and_effects": [str], "what_makes_it_high_quality": [str](観察できた具体的要因), "likely_tools_or_methods_guess": str(推測、confidence付き), "reproducible_with_code_or_free_tools": str},
 "structure": [{"t": "MM:SS", "section": str}], "retention_devices": [str], "not_observable": [str]}
全体で簡潔に(3,000字程度)。"""
def main(lst, out, model, max_usd):
    os.makedirs(out, exist_ok=True); L = json.load(open(lst)); total = 0.0; log = []
    from studio import cost_guard   # PROTOCOL 9c: estimate before the run (writes an estimate row) and enforce caps (COST_PROJECT=geo3d)
    est_in = 130 * 1200 * len(L); est_out = 6000 * len(L)   # ~130 tokens/s video+audio at low resolution, ~20 min average; ~6k output/video (assumption)
    proj = cost_guard.preflight("動画解析(geo3dとyoutube_quiet共通): 3D地理+日本語歴史 %d本" % len(L), model, est_in, est_out, run_id=os.environ.get("GITHUB_RUN_ID", ""), threshold_jpy=0)
    print("preflight projected JPY (upper bound)", proj, flush=True)
    for it in L:
        vid = it["video_id"]
        if total >= float(max_usd): log.append({"video_id": vid, "skipped": "cost guard"}); continue
        try:
            r = VA.analyze(vid, model, prompt=PROMPT + os.environ.get('PROMPT_EXTRA', ''), resolution="low", max_out=12000)
        except Exception as e:
            log.append({"video_id": vid, "error": str(e)[:300]}); print("ERR", vid, str(e)[:200], flush=True); continue
        u = r["usage"]; v, a = VA.video_input_confirmed(u); cost = r["cost_usd"]
        if cost is None: cost = (u["prompt"] or 0) * 0.5 / 1e6 + ((u["output"] or 0) + (u["thoughts"] or 0)) * 3.0 / 1e6   # conservative assumption, labelled
        total += cost
        json.dump({"meta": it, "model": model, "usage": u, "cost_usd_est": cost, "cost_basis": "price table" if r["cost_usd"] is not None else "assumed 0.5/3.0 USD per M", "video_tokens_counted": v, "audio_tokens_counted": a, "analysed": bool(v and a), "result": r["json"], "raw_text": None if r["json"] else r["text"][:4000]}, open(os.path.join(out, f"{vid}.json"), "w"), ensure_ascii=False, indent=1)
        log.append({"video_id": vid, "role": it.get("role"), "analysed": bool(v and a), "usage": u, "cost_usd": round(cost, 4), "seconds": r["seconds"]}); print(log[-1], flush=True)
    json.dump({"model": model, "total_usd_est": round(total, 3), "total_jpy_est": round(total * 150), "log": log}, open(os.path.join(out, "_run_log.json"), "w"), ensure_ascii=False, indent=1)
    print("TOTAL usd", round(total, 3), "jpy", round(total * 150))
if __name__ == "__main__": main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
