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
m = re.search(r"お気に入り\s*(?:登録)?\s*(\d[\d,]*)", txt)
row = {"observed_at_utc": datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z", "service_id": sid, "status": r.get("status"), "sales_listing": r.get("sales_listing"),
       "rating": r.get("rating"), "rating_count": r.get("rating_count"), "sales_seller_total": r.get("sales_seller_total"), "closed": r.get("closed"),
       "favorites": int(m.group(1).replace(",", "")) if m else None, "price_min": r.get("price_min")}
new = not os.path.exists(sys.argv[2])
with open(sys.argv[2], "a", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(row)); new and w.writeheader(); w.writerow(row)
print(row)
