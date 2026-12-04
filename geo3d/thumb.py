"""Thumbnail: hero frame + big text. Usage: thumb.py HERO.png TEXT OUT.png"""
import sys
from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"
def main(hero, text, out):
    im = Image.open(hero).convert("RGB").resize((1280, 720)); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, 0, 1280, 720], fill=(0, 0, 0, 40)); f = ImageFont.truetype(F, 120)
    lines = [text[i:i + 7] for i in range(0, len(text), 7)][:2]
    for k, l in enumerate(lines):
        d.text((50, 60 + k * 135), l, font=f, fill=(255, 235, 60), stroke_width=9, stroke_fill=(0, 0, 0))
    d.text((50, 640), "3D標高データで見る", font=ImageFont.truetype(F, 44), fill=(255, 255, 255), stroke_width=5, stroke_fill=(0, 0, 0))
    im.save(out, quality=92)
if __name__ == "__main__": main(*sys.argv[1:4])
