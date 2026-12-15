"""Reachability + size check of candidate high-resolution DEM sources from the Actions runner. Usage: terrain_probe.py OUTDIR"""
import json, os, sys, time, urllib.request
C = [("gsi_dem_png_z14_fuji", "https://cyberjapandata.gsi.go.jp/xyz/dem_png/14/14505/6468.png"),
     ("gsi_dem5a_z15", "https://cyberjapandata.gsi.go.jp/xyz/dem5a_png/15/29010/12937.png"),
     ("gsi_terms", "https://www.gsi.go.jp/ENGLISH/page_e30286.html"),
     ("aws_terrarium_z13", "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/13/7253/3234.png"),
     ("copernicus_glo30_listing", "https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N35_00_E138_00_DEM/Copernicus_DSM_COG_10_N35_00_E138_00_DEM.tif")]
def main(out):
    os.makedirs(out, exist_ok=True); res = []
    for n, u in C:
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; research-bot)"}), timeout=30) as r:
                b = r.read(); res.append({"name": n, "url": u, "status": r.status, "bytes": len(b), "ctype": r.headers.get("Content-Type"), "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
        except Exception as e:
            res.append({"name": n, "url": u, "error": str(e)})
    json.dump(res, open(os.path.join(out, "terrain_probe.json"), "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__": main(sys.argv[1])
