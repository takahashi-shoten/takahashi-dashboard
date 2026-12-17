"""C-24: measure AI answer agreement on a public IPA IPA Applied Information Technology Engineer (AP) AM exam (questions never saved; only per-question match flags + totals). Needs GEMINI_API_KEY."""
import base64, csv, json, re, subprocess, sys, urllib.request, html
from pathlib import Path
from . import gemini

MODEL = "gemini-3.8-flash"
BASE = "https://www.ipa.go.jp"
UA = {"User-Agent": "Mozilla/5.0 (research; low-rate)"}


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()


def find_ip():
    # index of exam-year pages -> newest page containing *_ap_am_qs.pdf and *_ap_am_ans.pdf
    idx = get(BASE + "/shiken/mondai-kaiotu/index.html").decode("utf-8", "ignore")
    pages = sorted(set(re.findall(r'href="(/shiken/mondai-kaiotu/\d{4}r\d{2}\.html)"', idx)), reverse=True)
    for p in pages[:8]:
        h = get(BASE + p).decode("utf-8", "ignore")
        qs = re.findall(r'href="([^"]*_ap_am_qs\.pdf)"', h); an = re.findall(r'href="([^"]*_ap_am_ans\.pdf)"', h)
        if qs and an:
            return p, BASE + qs[0], BASE + an[0]
    raise SystemExit("no ap_am pdfs found; pages=%s" % pages[:8])


def key_from(pdfbytes, tmp):
    f = Path(tmp) / "ans.pdf"; f.write_bytes(pdfbytes)
    t = subprocess.run(["pdftotext", "-layout", str(f), "-"], capture_output=True, text=True).stdout
    pairs = re.findall(r"(?<!\d)(\d{1,3})\s+([アイウエ])(?![ぁ-んァ-ン一-龥])", t)
    key = {}
    for n, a in pairs:
        n = int(n)
        if 1 <= n <= 80 and n not in key:
            key[n] = a
    return key, t[:0]


def ask(qs_b64):
    prompt = ("添付は応用情報技術者試験 午前の問題PDFです。問1〜問80のすべてについて、正解の選択肢の記号(ア・イ・ウ・エ)と、50字以内の理由を答えてください。"
              "JSON配列のみで返してください。形式: [{\"n\":1,\"a\":\"ア\",\"why\":\"...\"},...]")
    body = {"contents": [{"role": "user", "parts": [{"inline_data": {"mime_type": "application/pdf", "data": qs_b64}}, {"text": prompt}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    r = gemini.generate_content(MODEL, body, timeout=300)
    return json.loads(re.sub(r"^```(?:json)?|```$", "", gemini.text_of(r).strip()).strip()), gemini.usage(r)


def main(outdir, run_id="local"):
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    page, qs_url, an_url = find_ip()
    qs = get(qs_url); key, _ = key_from(get(an_url), out)
    (out / "ans.pdf").unlink(missing_ok=True)
    qb = base64.b64encode(qs).decode()
    runs = []; tin = tout = 0
    for k in range(2):
        arr, u = ask(qb)
        got = {int(x["n"]): x["a"] for x in arr if str(x.get("n", "")).isdigit()}
        tin += u.get("promptTokenCount", 0) or 0; tout += (u.get("candidatesTokenCount", 0) or 0) + (u.get("thoughtsTokenCount", 0) or 0)
        runs.append(got)
    flags = {n: [int(r.get(n) == key[n]) if n in key else None for r in runs] for n in range(1, 81)}
    scored = [n for n in range(1, 81) if n in key]
    rate = [sum(runs[i].get(n) == key[n] for n in scored) / max(1, len(scored)) for i in range(2)]
    json.dump({"model": MODEL, "exam_page": page, "key_items": len(key), "scored": len(scored), "rate_run1": rate[0], "rate_run2": rate[1],
               "both_runs_same_answer": sum(runs[0].get(n) == runs[1].get(n) for n in scored), "per_question_match_run1_run2": flags, "usage_tokens": [tin, tout]},
              open(out / "c24_accuracy.json", "w"), indent=1)
    # cost rows are written per call by gemini.generate_content (cost_guard, COST_PROJECT=global_demand)
    print(page, len(key), len(scored), rate, tin, tout)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "local")
