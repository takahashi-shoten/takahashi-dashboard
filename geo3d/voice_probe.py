"""Voice research probe (runs in Actions): (1) VOICEVOX speakers/styles in the engine image, (2) terms pages (original text saved with URL+time), (3) Gemini TTS-capable models. Output dir arg."""
import datetime, json, os, re, sys, urllib.request
out = sys.argv[1]; os.makedirs(out, exist_ok=True); now = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"); res = {"fetched_at": now}
def get(url, headers=None, timeout=40):
    req = urllib.request.Request(url, headers=headers or {"User-Agent": "Mozilla/5.0 (research probe)"})
    with urllib.request.urlopen(req, timeout=timeout) as r: return r.status, r.read()
try:
    st, b = get(os.environ.get("VOICEVOX_URL", "http://127.0.0.1:50021") + "/speakers"); sp = json.loads(b)
    res["voicevox_speakers"] = [{"name": s["name"], "styles": [{"id": x["id"], "name": x["name"]} for x in s["styles"]]} for s in sp]
except Exception as e: res["voicevox_speakers_error"] = str(e)
pages = {"voicevox_terms": "https://voicevox.hiroshiba.jp/term/", "voicevox_home": "https://voicevox.hiroshiba.jp/", "coeiroink_terms": "https://coeiroink.com/term", "gemini_terms": "https://ai.google.dev/gemini-api/terms",
         "gemini_tts_doc": "https://ai.google.dev/gemini-api/docs/speech-generation", "gemini_pricing": "https://ai.google.dev/gemini-api/docs/pricing", "voicevox_aoyama": "https://voicevox.hiroshiba.jp/product/aoyama_ryusei/",
         "voicevox_kurono": "https://voicevox.hiroshiba.jp/product/kurono_takehiro/", "voicevox_shirakami": "https://voicevox.hiroshiba.jp/product/shirakami_kotarou/", "voicevox_kenzaki": "https://voicevox.hiroshiba.jp/product/kenzaki_mesuo/"}
res["pages"] = {}
for k, u in pages.items():
    try:
        st, b = get(u); t = b.decode("utf-8", "replace"); open(f"{out}/{k}.html", "w", encoding="utf-8").write(t)
        txt = re.sub(r"\s+", " ", re.sub(r"<(script|style)[\s\S]*?</\1>|<[^>]+>", " ", t)); open(f"{out}/{k}.txt", "w", encoding="utf-8").write(txt[:60000]); res["pages"][k] = {"url": u, "status": st, "chars": len(txt)}
    except Exception as e: res["pages"][k] = {"url": u, "error": str(e)[:200]}
key = os.environ.get("GEMINI_API_KEY")
if key:
    try:
        st, b = get(f"https://generativelanguage.googleapis.com/v1beta/models?pageSize=200&key={key}"); ms = json.loads(b).get("models", [])
        res["gemini_models_tts"] = [m["name"] for m in ms if "tts" in m["name"].lower() or "audio" in m["name"].lower() or "speech" in m.get("description", "").lower()]; res["gemini_models_count"] = len(ms)
    except Exception as e: res["gemini_models_error"] = str(e)[:200]
json.dump(res, open(f"{out}/probe.json", "w"), ensure_ascii=False, indent=1); print(json.dumps({k: (v if k != "voicevox_speakers" else f"{len(v)} speakers") for k, v in res.items()}, ensure_ascii=False)[:3000])
