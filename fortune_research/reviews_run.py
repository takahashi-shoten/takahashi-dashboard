"""ココナラ占いカテゴリ(既存CSVの45件)の公開レビュー抜粋(購入者の文のみ・220字まで・氏名/日付/返信なし)を取得。3秒間隔。Usage: python3 reviews_run.py OUT.json"""
import csv, json, sys, time, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "commerce_research"))
from coconala_buyer_reviews import reviews
rows = [r for r in csv.DictReader(open(os.path.join(os.path.dirname(__file__), "..", "docs", "research", "commerce_data", "coconala_fortune_cat3_2026-11-30.csv"))) if r["status"] == "ok"]
out = {}
for r in rows:
    try: rv = reviews(r["id"])
    except Exception as e: rv = None
    out[r["id"]] = {"sales_listing": int(float(r["sales_listing"] or 0)), "price_min": int(float(r["price_min"] or 0)), "title": r["title"][:80], "reviews": rv}
    time.sleep(3)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print({k: (None if v["reviews"] is None else len(v["reviews"])) for k, v in out.items()})
