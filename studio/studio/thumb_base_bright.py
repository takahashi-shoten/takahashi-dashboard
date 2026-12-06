"""E1 thumbnail base v6: brighter, more saturated, higher-impact key art (the hit thumbnails are bright, saturated, high-contrast).
Same character brief as thumb_nobunaga (fictional, stylised, AI-drawn; no real portrait reused). Usage: python -m studio.thumb_base_bright OUT_DIR"""
import sys
from pathlib import Path

from . import visuals, thumb_nobunaga as tn

BRIGHT = ("Make the whole image BRIGHT and vivid: the burning temple is an enormous wall of orange-yellow flames filling the whole background with a glowing sky, "
          "high saturation, strong contrast, bright highlights on the face and armour, golden rim light, embers flying. Not dark or murky. ")
EXPR = "Expression: wide-eyed shock and alarm, eyebrows raised, mouth slightly open, eyes bright, gaze straight at the viewer."
STYLE = tn.STYLE


def main(argv=None):
    out = Path(argv[0] if argv else "work/bright"); out.mkdir(parents=True, exist_ok=True)
    g = visuals.GeminiImage(model="gemini-3.1-flash-image", style="illustration")
    g.STYLES = dict(g.STYLES, nobunaga_anime=STYLE); g.style = "nobunaga_anime"
    for i in (1, 2, 3):
        p = out / f"base_k{i}.png"
        g.generate(tn.BASE + BRIGHT + EXPR, p, size=tn.SIZE)
        print("generated", p, flush=True)
    print("usage:", g.usage)


if __name__ == "__main__":
    main(sys.argv[1:])
