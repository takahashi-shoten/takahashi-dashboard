"""Public App Store product pages of top exam-prep apps: extract the displayed in-app-purchase list (names + prices) and ads/subscription hints. Public display only. 2s spacing. Usage: python3 monetization_probe.py OUT.json"""
import json, re, sys, time, urllib.request, html
SEL = [["us", 1394069110, "Zutobi: Permit & Driving Prep", 239444], ["jp", 1222472255, "英語の友　旺文社リスニングアプリ", 222115], ["us", 513850893, "DMV Genie: Permit Test 2026", 184671], ["jp", 843003884, "漢字検定・漢検漢字トレーニング", 148813], ["jp", 934285492, "運転免許 普通自動車免許 学科試験問題集 - 独学TODAY", 74731], ["jp", 1257989186, "トレーニング TOEIC ® test", 62534], ["us", 1553740877, "DMV Practice Test・2026", 62008], ["jp", 1060016132, "abceed: TOEIC®・英語学習・英検・英会話アプリ", 57644], ["jp", 1437470550, "宅建 過去問 2027 - 独学TODAY", 44403], ["jp", 979484072, "仮免・仮免許問題集 仮免学科試験 - 独学TODAY", 40383], ["jp", 1471082810, "英検®トレーニング - 2級から3級に対応", 40025], ["jp", 935509988, "看護師国家試験対策 看護roo!国試", 39024], ["jp", 1545323255, "簿記3級 解説付き問題集 - 独学TODAY", 33334], ["us", 625614526, "NCLEX RN Mastery Exam - 2026", 31474], ["jp", 1500256914, "介護福祉士 過去問 (解説と模試つき)", 28193], ["jp", 1507203854, "英語学習・英単語・TOEIC® 英語リスニングのbooco", 24781]]
out = []
for cc, aid, name, rc in SEL:
    u = f"https://apps.apple.com/{cc}/app/id{aid}"
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; demand-research; low-rate)", "Accept-Language": "ja,en"})
        b = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
    except Exception as e:
        out.append({"cc": cc, "id": aid, "name": name, "error": str(e)[:80]}); time.sleep(2); continue
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
    m = re.search(r"(App内課金|In-App Purchases|App 내 구입|App 內購買項目)(.{0,700})", t)
    iap = re.findall(r"([^\s][^¥$₩NT]{2,40}?)\s*((?:¥|\$|₩|NT\$)\s?[\d,\.]+)", m.group(2)) if m else []
    out.append({"cc": cc, "id": aid, "name": name, "rating_count": rc, "iap_block": (m.group(0)[:500] if m else None), "iap_items": iap[:12], "mentions_subscription": bool(re.search(r"サブスク|定期購入|subscription|月額|年額|週", t, re.I)), "mentions_ads": bool(re.search(r"広告|Ads", t))})
    time.sleep(2)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print([(o["name"][:14], len(o.get("iap_items", [])), o.get("error")) for o in out])
