"""C-12 listing watch: ONE public page fetch per run (robots allow /services/ID), appends a row to a time series CSV. Public values only: sales count, rating, rating count, seller total, closed flag, favorites (if shown). Usage: python3 c12_listing_watch.py CONFIG.json SERIES.csv"""
import csv, datetime, html, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from coconala_listing_probe import probe
cfg = json.load(open(sys.argv[1])); sid = cfg.get("service_id")
if not sid:
    print("service_id not set; nothing to do"); sys.exit(0)
r = probe(str(sid))
t = subprocess.run(["curl", "-sS", "-m", "25", "-L", "-A", "Mozilla/5.0 (non-commercial research; low volume)", f"https://coconala.com/services/{sid}"], capture_output=True, text=True).stdout
txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S))))
m = re.search(r"お気に入り\s*\(\s*(\d[\d,]*)\s*\)", txt)
row = {"observed_at_utc": datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z", "service_id": sid, "status": r.get("status"), "sales_listing": r.get("sales_listing"),
       "rating": r.get("rating"), "rating_count": r.get("rating_count"), "sales_seller_total": r.get("sales_seller_total"), "closed": r.get("closed"),
       "favorites": int(m.group(1).replace(",", "")) if m else None, "price_min": r.get("price_min")}
ctx = [txt[max(0, x.start()-60): x.start()+80] for x in re.finditer(r"お気に入り", txt)][:6]
json.dump({"observed_at_utc": row["observed_at_utc"], "favorites_context": ctx}, open(os.path.join(os.path.dirname(sys.argv[2]), "c12_listing_debug.json"), "w"), ensure_ascii=False, indent=1)
prev = None
if os.path.exists(sys.argv[2]):
    with open(sys.argv[2], encoding="utf-8") as f:
        rr = [x for x in csv.DictReader(f) if x.get("status") == "ok"]
    prev = rr[-1] if rr else None
def _i(v):
    try: return int(v)
    except (TypeError, ValueError): return 0
if prev is not None and (_i(row["sales_listing"]) > _i(prev.get("sales_listing")) or _i(row["rating_count"]) > _i(prev.get("rating_count")) or _i(row["favorites"]) > _i(prev.get("favorites"))):
    json.dump({"detected_at_utc": row["observed_at_utc"], "service_id": sid, "previous": {k: prev.get(k) for k in ("observed_at_utc", "sales_listing", "rating_count", "favorites")}, "now": {k: row[k] for k in ("sales_listing", "rating_count", "favorites")}, "note": "public-page increase (sales/rating/favorites). Consultations are NOT visible publicly; rely on Coconala app notification as primary."}, open(os.path.join(os.path.dirname(sys.argv[2]), "c12_ALERT.json"), "w"), ensure_ascii=False, indent=1)
new = not os.path.exists(sys.argv[2])
with open(sys.argv[2], "a", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(row)); new and w.writeheader(); w.writerow(row)
print(row)
