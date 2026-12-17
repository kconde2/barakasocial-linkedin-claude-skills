"""Render a reviewed local JSON shortlist into PNGs and a static gallery."""
import argparse
from functools import lru_cache
from html import escape
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont, ImageOps


@lru_cache(maxsize=64)
def font(size, custom):
    for path in ([custom] if custom else ["DejaVuSans-Bold.ttf",
                 "/System/Library/Fonts/Supplemental/Arial Bold.ttf", "arialbd.ttf"]):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    raise ValueError("Provide a readable bold TrueType font with --font")


def required(obj, key):
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"missing {key}")
    return value.strip()


def lettering(draw, text, box, maximum, minimum, custom):
    x, y, w, h = box
    if len(text) > 500:
        raise ValueError("text overflow: shorten the caption")
    for size in range(maximum, minimum - 1, -2):
        face = font(size, custom)
        lines = []
        for paragraph in text.splitlines():
            line = ""
            for word in paragraph.split():
                trial = (line + " " + word).strip()
                if line and draw.textlength(trial, font=face) > w:
                    lines.append(line)
                    line = word
                else:
                    line = trial
            lines.append(line)
        block = "\n".join(lines)
        style = dict(font=face, align="center", spacing=size // 5)
        left, top, right, bottom = draw.multiline_textbbox((0, 0), block, **style)
        if right-left <= w and bottom-top <= h:
            pos = (x + (w-right-left)//2, y + (h-bottom-top)//2)
            draw.multiline_text(pos, block, fill="black", **style)
            return
    raise ValueError("text overflow: shorten the caption")


def speech_bubble(draw, item, text, custom, preview):
    if item.get("attribution_checked") is not True:
        raise ValueError("review attribution: no invented real-person quotes")
    box = item.get("bubble", [70, 300, 600, 240])
    tip = item.get("tail", [740, 670])
    for points, count in [(box, 4), (tip, 2)]:
        if not isinstance(points, list) or len(points) != count or any(type(n) is not int for n in points):
            raise ValueError("expected integer pixel coordinates")
    x, y, w, h = box
    tx, ty = tip
    floor = 274 if preview else 210
    if not (8 <= x and floor <= y and w >= 200 and h >= 120 and x+w <= 1192 and y+h <= 1192
            and 8 <= tx <= 1192 and floor <= ty <= 1192):
        raise ValueError("bubble and tail must fit inside the scene")
    # Start on a flat side facing the speaker, never over the lettering.
    cx, cy = x+w//2, y+h//2
    if ty < y-20 or ty > y+h+20:
        edge = y if ty < y else y+h
        center = max(x+72, min(x+w-72, (cx+tx)//2))
        a, b = (center-28, edge), (center+28, edge)
    elif tx < x-20 or tx > x+w+20:
        edge = x if tx < x else x+w
        a, b = (edge, cy-22), (edge, cy+22)
    else:
        raise ValueError("aim the tail outside the bubble")
    draw.rounded_rectangle((x, y, x+w, y+h), radius=32, fill="white", outline="black", width=7)
    draw.polygon([a, (tx, ty), b], fill="white")
    draw.line([a, (tx, ty), b], fill="black", width=7)
    lettering(draw, text, (x+30, y+24, w-60, h-48), 60, 38, custom)


RIGHTS = {"supplied": "User supplied", "licensed": "Compatible licence",
          "unknown": "Unverified", "cleared": "Cleared by reviewer"}


def render(item, base, preview, custom):
    layout = required(item, "layout")
    photos = item.get("photos")
    counts = {"single": 1, "rows": 2, "speech": 1}
    if not isinstance(photos, list) or len(photos) != counts.get(layout):
        raise ValueError("single and speech need one photo; rows needs two")
    for photo in photos:
        required(photo, "source")
        if photo.get("privacy_checked") is not True:
            raise ValueError("privacy not verified")
        rights = required(photo, "rights")
        if rights == "cleared":
            required(photo, "evidence")
        elif rights not in RIGHTS:
            raise ValueError("excluded or invalid rights status")

    image = Image.new("RGB", (1200, 1200), "white")
    draw = ImageDraw.Draw(image)
    if layout == "speech":
        setup, payoff = "", required(item, "speech")
    else:
        setup, payoff = required(item, "setup"), required(item, "payoff")
    title = ""
    if layout == "single":
        boxes = [(0, 0, 1200, 720)]
        lettering(draw, setup, (44, 744, 1112, 158), 60, 40, custom)
        lettering(draw, payoff, (44, 924, 1112, 244), 100, 64, custom)
    else:
        title = required(item, "title")
        lettering(draw, title, (40, 16, 1120, 164), 76, 44, custom)
        boxes = [(0, 200, 1200, 1000)]
    if layout == "rows":
        boxes = [(0, 204, 596, 492), (0, 704, 596, 496)]
        lettering(draw, setup, (636, 236, 532, 428), 64, 40, custom)
        lettering(draw, payoff, (636, 736, 532, 432), 68, 40, custom)
        draw.rectangle((596, 200, 603, 1199), fill="black")
        for y in (200, 700):
            draw.rectangle((0, y-4, 1199, y+3), fill="black")
    for photo, (x, y, width, height) in zip(photos, boxes):
        with Image.open(base / required(photo, "file")) as raw:
            rgb = ImageOps.exif_transpose(raw).convert("RGB")
            image.paste(ImageOps.fit(rgb, (width, height), method=Image.Resampling.LANCZOS), (x, y))
    if layout == "speech":
        speech_bubble(draw, item, payoff, custom, preview)
    if preview:
        draw.rectangle((0, 204, 595, 265), fill="black")
        draw.text((10, 210), "PRIVATE / APERÇU PRIVÉ", font=font(36, custom), fill="white")
    return image, (layout, title, setup, payoff)


def gallery(args):
    items = json.loads(args.manifest.read_text(encoding="utf-8"))
    if not isinstance(items, list) or not items:
        raise ValueError("expected a nonempty array")
    if args.out.exists():
        raise ValueError("choose a new output directory")
    rows = ['<!doctype html><meta charset="utf-8"><title>Gallery</title>',
            '<style>td,th{padding:10px;white-space:pre-line}img{width:240px}</style>',
            '<table><tr><th>#<th>Image<th>Layout<th>Title<th>Setup<th>Payoff<th>Rights<th>Why</tr>']
    with TemporaryDirectory(dir=args.out.parent) as tmp:
        for i, item in enumerate(items, 1):
            image, cells = render(item, args.manifest.parent, args.preview, args.font)
            name = f"{i}-private.png" if args.preview else f"{i}.png"
            image.save(Path(tmp) / name)
            status = "PRIVATE / APERÇU PRIVÉ" if args.preview else " / ".join(
                RIGHTS[p["rights"].strip()] for p in item["photos"])
            cells += (status, item.get("why", ""))
            rows.append(f'<tr><td>{i}<td><img src="{name}" alt="{i}">' +
                        ''.join(f'<td>{escape(cell)}' for cell in cells) + '</tr>')
        (Path(tmp) / 'gallery.html').write_text('\n'.join(rows + ['</table>']), encoding='utf-8')
        Path(tmp).rename(args.out)
    print((args.out / 'gallery.html').resolve())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("out", type=Path, help="new directory under an existing private parent")
    parser.add_argument("--font", help="path to bold TTF")
    parser.add_argument("--preview", action="store_true", help="mark every image private; never transfer")
    try:
        gallery(parser.parse_args())
    except (ValueError, OSError, AttributeError, TypeError, Image.DecompressionBombError) as exc:
        parser.error(str(exc))
