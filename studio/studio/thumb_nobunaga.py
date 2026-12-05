"""E1 thumbnail candidates (owner/parent direction 2026-12-05): a handsome modern anime/game-style Sengoku warlord face close-up + burning Honnoji background.
Fictional stylised design (a historical figure of ~440 years ago, AI-drawn; no real portrait/photo reused). Text is drawn locally (the model garbles Japanese).
Single-element variants vs the baseline: B1 baseline, B2 expression only, B3 palette only, B4 text only. Also writes 168px-wide versions and a comparison sheet."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from . import visuals

FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SIZE = (1280, 720)
STYLE = ("Polished modern Japanese anime / AAA game key-art illustration, crisp line work, strong cinematic rim light from fire, deep shadows and high contrast, "
         "very readable at thumbnail size. A fictional character design only. No text, letters, logos or watermarks anywhere in the image.")
BASE = ("Dramatic thumbnail key art. A handsome sharp-featured Japanese samurai warlord of the Sengoku era (a fictional, stylised character design): sharp eyes, a short topknot, a faint moustache, "
        "wearing dark armour with a red Western-style cape (nanban cloak) and a small family crest (a stylised five-petal melon crest, mokko) on the chest. "
        "FACE CLOSE-UP, the face large on the RIGHT half of the frame (head and shoulders, the eyes about one third from the top, the face about 70% of the frame height), lit by firelight from the side. "
        "Behind him, a Japanese temple compound (wooden halls with tiled roofs) burning fiercely at dawn, flames and black smoke and sparks. "
        "The LEFT 40% of the frame is dark smoke with little detail so large text can be placed there. ")
EXPR = {"resolute": "Expression: calm resolve with a faint resigned smile, steady gaze straight at the viewer, eyes sharp and bright.",
        "shock": "Expression: wide-eyed shock and alarm, eyebrows raised, mouth slightly open, eyes bright, gaze straight at the viewer."}
PAL = {"fire": "Palette: hot orange and red fire against near-black, warm dawn glow.",
       "cool": "Palette: cold teal-blue pre-dawn sky and smoke contrasting with bright orange flames and warm light on the face."}
TEXTS = {"b1": ("是非に", "及ばず"), "b4": ("本能寺", "最期の朝")}
VARIANTS = {"b1": ("resolute", "fire", "b1"), "b2": ("shock", "fire", "b1"), "b3": ("resolute", "cool", "b1"), "b4": ("resolute", "fire", "b4")}


def font(px):
    return ImageFont.truetype(FONT, px, index=0)


def compose(base_path, lines, out_path):
    W, H = SIZE
    im = Image.open(base_path).convert("RGB").resize(SIZE, Image.LANCZOS)
    shade = Image.new("L", SIZE, 0)
    sd = ImageDraw.Draw(shade)
    for x in range(W):
        sd.line((x, 0, x, H), fill=int(150 * max(0.0, 1 - x / (W * 0.55))))
    im = Image.composite(Image.new("RGB", SIZE, (0, 0, 0)), im, shade.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    px = 200
    y = 70
    for i, t in enumerate(lines):
        while d.textlength(t, font=font(px)) > W * 0.50 and px > 90:
            px -= 6
    for i, t in enumerate(lines):
        d.text((40, y), t, font=font(px), fill=(255, 235, 0) if i == 0 else (255, 255, 255), stroke_width=14, stroke_fill=(0, 0, 0))
        y += px + 24
    im.save(out_path)


def main(argv=None):
    out = Path(argv[0] if argv else "work/thumbs_e1"); out.mkdir(parents=True, exist_ok=True)
    g = visuals.GeminiImage(model="gemini-3.1-flash-image", style="illustration")
    g.STYLES = dict(g.STYLES, nobunaga_anime=STYLE); g.style = "nobunaga_anime"
    made = {}
    for key in ("b1", "b2", "b3"):
        ex, pal, _ = VARIANTS[key]
        p = out / f"base_{key}.png"
        g.generate(BASE + EXPR[ex] + " " + PAL[pal], p, size=SIZE)
        made[key] = p
        print("generated", key, flush=True)
    made["b4"] = made["b1"]
    for key, (ex, pal, txt) in VARIANTS.items():
        compose(made[key], TEXTS[txt], out / f"thumb_{key}.png")
    sheet = Image.new("RGB", (168 * 4 + 50, 95 + 20), (30, 30, 30)); x = 10
    for key in VARIANTS:
        small = Image.open(out / f"thumb_{key}.png").resize((168, 95), Image.LANCZOS)
        small.save(out / f"thumb_{key}_168.png"); sheet.paste(small, (x, 10)); x += 168 + 10
    sheet.save(out / "sheet_168.png")
    sheet.resize((sheet.width * 3, sheet.height * 3), Image.NEAREST).save(out / "sheet_168_x3.png")
    print("usage:", g.usage)


if __name__ == "__main__":
    main(sys.argv[1:])
