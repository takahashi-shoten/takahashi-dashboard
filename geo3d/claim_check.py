"""Verify title/thumbnail claims with Gemini + Google Search. Usage: claim_check.py OUT.json"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "studio"))
from studio import gemini
CLAIMS = ["駿河湾は日本で最も深い湾である(『日本一深い湾』と言ってよいか)", "駿河湾の最深部の水深は約2,500メートルである", "富士山の標高は3,776メートルである", "富士山と駿河湾は地理的に隣接している(富士川河口付近から駿河湾が始まる)"]
PROMPT = "次の各主張を、Google検索で一次資料・公的機関(海上保安庁、国土地理院、気象庁、自治体等)に当たって検証し、JSONのみで返す: {\"results\":[{\"claim\":\"\",\"verdict\":\"true|false|nuanced\",\"evidence\":\"\",\"source\":\"\",\"safe_wording\":\"\"}]}。断定が危うい場合は safe_wording に安全な言い回しを書く。"
def main(out):
    body = {"systemInstruction": {"parts": [{"text": PROMPT}]}, "contents": [{"parts": [{"text": json.dumps(CLAIMS, ensure_ascii=False)}]}], "tools": [{"google_search": {}}]}
    r = gemini.generate_content(os.environ.get("GEO3D_GEMINI_MODEL", "gemini-pro-latest"), body); t = gemini.text_of(r); m = re.search(r"\{.*\}", t, re.S)
    json.dump({"usage": gemini.usage(r), "result": json.loads(m.group(0)) if m else t}, open(out, "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__": main(sys.argv[1])
