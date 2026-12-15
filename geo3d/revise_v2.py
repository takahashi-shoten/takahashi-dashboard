"""Revise G1v2 with the parent's search-based QA findings, then Gemini re-review. Usage: revise_v2.py SCRIPT.json QA.md OUTDIR"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "studio"))
import two_vendor_loop as T
def main(sp, qa, out):
    os.makedirs(out, exist_ok=True); script = json.load(open(sp)); qa_text = open(qa, encoding="utf-8").read()
    issues = {"parent_claude_qa": qa_text, "must_do": [
        "『有力視』『同じ活動が山を高くする』『疑いの余地はありません』『言えるのです』等の断定・因果の言い過ぎを、『一般に〜と説明されています』『〜と考えられています』に弱める。出典のない因果を作らない",
        "伊豆半島の衝突を、富士山の高さや約6,000mの落差の要因として列挙しない。伊豆半島の衝突は、丹沢山地などの急激な隆起や南部フォッサマグナの成因に関わったとされる別の話題として述べ、富士山の高さ・落差との直接の因果は『確認されていない/説が分かれる』と明示する(第4節『説が分かれる点』は、この『因果は確認されていない』点を中心にする)。結論でも要因として列挙しない",
        "駿河湾の最深部までの距離は『およそ100km前後』と書かず、『この映像の地図データ上で約90km』と書く(座標から計算した実測値 約90.7km)",
        "駿河湾が日本一深いこと・最深部約2,500m・駿河トラフがプレート境界・静岡県の資料に『富士山との高低差6000m』とある・富士山が3プレートの会合部は裏付け済みで、そのまま使ってよい",
        "『崖のように』は削除。『縦方向を約1.8倍に強調』は残す",
        "山場の独立sectionと、短文(平均40字以内)、7section構成は維持。文字数は2,300字前後まで戻す(削った分は、確認済みの事実の言い換えと、山場の数字の言い切りで補う)"]}
    new, u = T.revise(script, issues); rv = T.gemini_review(new)
    json.dump(new, open(os.path.join(out, "script.json"), "w"), ensure_ascii=False, indent=1); json.dump(rv, open(os.path.join(out, "review.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({"revise_usage": u, "chars": new["_chars"], "gemini_verdict": rv.get("verdict"), "issues": len(rv.get("issues", [])), "unverified": len(rv.get("unverified_claims", []))}, open(os.path.join(out, "log.json"), "w"), indent=1)
    print(open(os.path.join(out, "log.json")).read())
if __name__ == "__main__": main(*sys.argv[1:4])
