"""Fetch official YouTube help pages (public) to verify human-required steps. Stores title + stripped text. Usage: terms_probe.py OUTDIR"""
import json, os, re, sys, time, urllib.request
URLS = ["https://support.google.com/youtube/answer/72851?hl=en", "https://support.google.com/youtube/answer/14328491?hl=en",
        "https://support.google.com/youtube/answer/171664?hl=en", "https://support.google.com/youtube/answer/1646861?hl=en",
        "https://support.google.com/youtube/answer/1320064?hl=en"]
def main(out):
    os.makedirs(out, exist_ok=True); res = []
    for u in URLS:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; research-bot)"})
            h = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
            t = re.search(r"<title>(.*?)</title>", h, re.S); txt = re.sub(r"\s+", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", h, flags=re.S))
            res.append({"url": u, "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "title": t.group(1).strip() if t else None, "text": txt[:6000], "keyfacts": [m.group(0) for m in re.finditer(r"[^.]{0,200}(subscribers|watch hours|views|verif|phone|monetiz|disclos|AdSense|18|eligib)[^.]{0,200}\.", txt)][:60]})
        except Exception as e:
            res.append({"url": u, "error": str(e)})
    json.dump(res, open(os.path.join(out, "terms_probe.json"), "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__": main(sys.argv[1])
