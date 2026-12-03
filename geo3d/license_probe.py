"""Fetch public license/terms pages of DEM sources via Actions; store stripped text. Usage: license_probe.py OUTDIR"""
import json, os, re, sys, time, urllib.request
U = ["https://registry.opendata.aws/copernicus-dem/", "https://registry.opendata.aws/terrain-tiles/",
     "https://spacedata.copernicus.eu/documents/20123/121286/Copernicus+DEM+Licence+(ESA).pdf", "https://portal.opentopography.org/datasetMetadata?otCollectionID=OT.032021.4326.1"]
def main(out):
    os.makedirs(out, exist_ok=True); res = []
    for u in U:
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; research-bot)"}), timeout=30) as r:
                b = r.read(); ct = r.headers.get("Content-Type", "")
            t = b.decode("utf-8", "replace") if "html" in ct or "text" in ct else ""
            txt = re.sub(r"\s+", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", t, flags=re.S))
            facts = [m.group(0) for m in re.finditer(r"[^.]{0,220}(licen[cs]e|attribut|commercial|Terms|credit)[^.]{0,220}\.", txt, re.I)][:25]
            res.append({"url": u, "ctype": ct, "bytes": len(b), "facts": facts, "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
        except Exception as e:
            res.append({"url": u, "error": str(e)})
    json.dump(res, open(os.path.join(out, "license_probe.json"), "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__": main(sys.argv[1])
