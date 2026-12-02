"""Japan (and a few other countries) exam-prep / qualification apps: iTunes Search (official public API) -> rating counts, price, genre, seller, release/update dates.
Rating count = public display (lower-bound proxy of downloads/purchases), NOT revenue. 1s spacing. Usage: python3 exam_apps_probe.py OUT.json"""
import json, sys, time, urllib.request, urllib.parse
UA = "Mozilla/5.0 (compatible; demand-research; low-rate)"
Q = {"jp": ["運転免許 学科試験", "原付 免許 問題", "宅建 過去問", "危険物取扱者 過去問", "ITパスポート 過去問", "基本情報技術者 過去問", "日商簿記 過去問", "FP技能士 過去問", "看護師国家試験 過去問", "英検 過去問", "TOEIC 問題", "漢字検定 問題", "公務員試験 過去問", "資格 試験 問題集", "介護福祉士 過去問", "社労士 過去問"],
     "kr": ["운전면허 필기", "한국사능력검정시험 기출", "공인중개사 기출"], "tw": ["駕照 筆試 題庫", "證照 考試 題庫"], "us": ["driver license test practice", "nclex practice", "real estate exam prep"]}
out = {}
for cc, qs in Q.items():
    for q in qs:
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://itunes.apple.com/search?term={urllib.parse.quote(q)}&country={cc}&entity=software&limit=15", headers={"User-Agent": UA}), timeout=25) as r:
                res = json.loads(r.read())["results"]
        except Exception as e:
            out[f"{cc}|{q}"] = {"error": str(e)[:80]}; time.sleep(1); continue
        out[f"{cc}|{q}"] = [{"id": a["trackId"], "name": a.get("trackName"), "seller": a.get("sellerName"), "genre": a.get("primaryGenreName"), "price": a.get("price"), "currency": a.get("currency"),
                             "rating_count": a.get("userRatingCount"), "rating_avg": a.get("averageUserRating"), "released": (a.get("releaseDate") or "")[:10], "updated": (a.get("currentVersionReleaseDate") or "")[:10]} for a in res]
        time.sleep(1)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print({k: (len(v) if isinstance(v, list) else v) for k, v in out.items()})
