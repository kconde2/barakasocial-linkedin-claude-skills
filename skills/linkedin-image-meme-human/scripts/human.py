"""Local reaction-pair compositor. Clearance is a human decision, never inferred."""
import argparse
import base64
import hashlib
import io
import json
import re
import tempfile
from html import escape
from pathlib import Path


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        f.write(text.encode('utf-8'))
    Path(f.name).replace(path)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def font(size):
    from PIL import ImageFont
    for name in ('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 'DejaVuSans-Bold.ttf', 'arialbd.ttf', 'LiberationSans-Bold.ttf'):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    raise ValueError('Install Arial Bold or DejaVu Sans Bold')


def caption(draw, text, y, accent):
    for size in range(78, 35, -2):
        face = font(size)
        lines = []
        for part in text.splitlines():
            line = ''
            for word in part.split():
                candidate = (line + ' ' + word).strip()
                if line and draw.textlength(candidate, font=face) > 550:
                    lines.append(line)
                    line = word
                else:
                    line = candidate
            lines.append(line)
        height = size * 6 // 5
        if any(re.match(r'^[!?;:»]', line) for line in lines):
            continue
        if len(lines)*height <= 530 and all(draw.textlength(line, font=face) <= 550 for line in lines):
            break
    else:
        raise ValueError('Shorten the caption')
    top = y + (600 - len(lines)*height)//2
    for line in lines:
        x = 28
        for word in line.split():
            red = accent and word.strip('“”«».,!?:;"').casefold() == accent.casefold()
            draw.text((x, top), word, font=face, anchor='la', fill='#cc161e' if red else 'black')
            x += draw.textlength(word+' ', font=face)
        top += height


def render(path, item, data, private):
    from PIL import Image, ImageOps, ImageDraw
    canvas = Image.new('RGB', (1200, 1200), 'white')
    pen = ImageDraw.Draw(canvas)
    with Image.open(path) as raw:
        src = ImageOps.exif_transpose(raw).convert('RGB')
    w, h = src.size
    defaults = {'horizontal': [(0,0,w//2,h),(w//2,0,w,h)], 'vertical': [(0,0,w,h//2),(0,h//2,w,h)]}
    boxes = item.get('boxes', defaults[item['layout']])
    if len(boxes) != 2:
        raise ValueError('Two crops required')
    for n, (x,y,r,b) in enumerate(boxes):
        if not (0 <= x < r <= w and 0 <= y < b <= h):
            raise ValueError('Crop outside source')
        tile = ImageOps.fit(src.crop((x,y,r,b)), (584,600), centering=(.5,.4))
        canvas.paste(tile, (616,600*n))
        caption(pen, data['captions'][n], n*600, data.get('accent') if n else None)
    pen.rectangle((0,598,1199,602), fill='black')
    if private:
        pen.rectangle((616,1156,1199,1199), fill='black')
        pen.text((908,1178), 'APERÇU PRIVÉ', font=font(24), anchor='mm', fill='white')
    return canvas


RIGHTS = {'supplied': 'Image fournie', 'licensed': 'Licence compatible',
          'unknown': 'Droits non vérifiés', 'cleared': 'Autorisation documentée'}


def eligible(rights, evidence):
    return rights in RIGHTS and (rights != 'cleared' or (isinstance(evidence, str) and bool(evidence.strip())))


def gallery(args, history):
    data = load(args.manifest)
    if args.limit < 1 or len(data['captions']) != 2 or not all(t.strip() for t in data['captions']) or len(data['emotion']) != 2:
        raise ValueError('Require positive limit, two captions and two emotions')
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    parts = ['<!doctype html><meta charset=utf-8><style>table{width:100%;border-collapse:collapse}td{padding:9px;border-bottom:1px solid #8886;overflow-wrap:anywhere}summary{cursor:zoom-in;list-style:none}img{width:min(100%,255px);display:block}details[open] img{width:100%}a{color:inherit}td:first-child{width:52%}tr:has(details[open]) td:first-child{width:80%}@media(max-width:480px){td,td:first-child{display:block;width:auto}}</style><table>']
    seen = {key: {row[key] for row in history} for key in ('id','source','sha256')}
    def score(it):
        return sum(a == b for a,b in zip(it['emotion'], data['emotion']))
    for item in sorted(data['items'], key=score, reverse=True):
        if len(rows) >= args.limit:
            break
        rights = item.get('rights','unknown')
        evidence = item.get('evidence','')
        if item.get('same_person') is not True or not eligible(rights, evidence):
            continue
        if not item['source'].strip() or not item['id'].strip():
            continue
        path = args.manifest.parent / item['file']
        row = dict(id=item['id'], source=item['source'], sha256=digest(path))
        if any(row[k] in seen[k] for k in seen):
            continue
        for k in seen:
            seen[k].add(row[k])
        picture = render(path, item, data, args.preview)
        num = f'{len(rows)+1:02}'
        filename = ('preview-' if args.preview else 'V') + num + '.jpg'
        target = out / filename
        if target.is_symlink() or target.resolve() == path.resolve():
            raise ValueError('Use a fresh output directory')
        picture.save(target, quality=95, subsampling=0)
        row.update(file=filename, rendered=digest(target), rights=rights, evidence=evidence if rights == 'cleared' else '')
        rows.append(row)
        buf = io.BytesIO()
        picture.resize((700,700)).save(buf, 'JPEG', quality=89)
        enc = base64.b64encode(buf.getvalue()).decode('ascii')
        source = escape(row['source'])
        if re.match('^https?://',source):
            source = f'<a href="{source}" target="_blank" rel="noreferrer">{source}</a>'
        label = 'Aperçu privé · private preview' if args.preview else RIGHTS[rights]
        first, last = map(escape,data['captions'])
        reaction = ' → '.join(map(escape,item['emotion']))
        parts.append(f'<tr><td><details><summary><img src="data:image/jpeg;base64,{enc}" alt="{num} · {reaction}"></summary>{source}<br>{escape(row["evidence"])}</details></td><td><b>{num} · {reaction}</b><p>1 · {first}</p><p>2 · Chute : {last}</p><small>{label}</small></td></tr>')
    parts.append('</table>' if rows else '</table>Aucune paire admissible.')
    put(out/'index.html',''.join(parts))
    put(out/'report.json', json.dumps(dict(preview=args.preview,items=rows),ensure_ascii=False,indent=2))
    print(len(rows), out/'index.html')


def record(args, history):
    report = load(args.report)
    matches = [r for r in report['items'] if r['id'] == args.id]
    if report.get('preview') is not False or len(matches) != 1 or not args.post.strip():
        raise ValueError('Normal render and verified post required')
    row = matches[0]
    if (not eligible(row['rights'], row.get('evidence')) or not re.fullmatch(r'V[0-9]+\.jpg', row['file'])
            or digest(args.report.parent/row['file']) != row['rendered']):
        raise ValueError('Invalid status or changed file')
    entry = dict(post=args.post, **{k: row[k] for k in ('id','sha256','source','rendered')})
    if entry not in history:
        put(args.history, json.dumps(history+[entry],ensure_ascii=False,indent=2))
    print(args.post, args.id)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True)
    g = sub.add_parser('gallery')
    g.add_argument('manifest',type=Path)
    g.add_argument('out',type=Path)
    g.add_argument('--limit',type=int,default=3)
    g.add_argument('--preview',action='store_true')
    g.add_argument('--history',type=Path)
    g.set_defaults(run=gallery)
    r = sub.add_parser('record')
    r.add_argument('report',type=Path)
    r.add_argument('id')
    r.add_argument('--history',type=Path,required=True)
    r.add_argument('--post',required=True)
    r.set_defaults(run=record)
    args = parser.parse_args()
    try:
        history = load(args.history) if args.history and args.history.exists() else []
        args.run(args,history)
    except (ValueError,TypeError,KeyError,OSError,AttributeError,ImportError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
