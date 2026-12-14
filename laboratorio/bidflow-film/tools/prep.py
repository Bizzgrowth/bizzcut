# Prepares the real drawing sheets used in the film.
# - renders pages from the two PDF sets
# - replaces each title block with a neutral one (no firm, owner, address or logo)
# - exports the word layer (text + bbox in PDF points) of the hero set for search / evidence
# - exports the 2D-reconstruction geometry already computed by the product (data/plan_geometry)
# Output: assets/real/*.jpg, assets/real/thumbs/*.jpg, assets/real/data.js
#   tools/.venv/Scripts/python.exe tools/prep.py [--only hero|thumbs|data]
import json, sys, re
from pathlib import Path
import pymupdf
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'real'; (OUT / 'thumbs').mkdir(parents=True, exist_ok=True)
PRIME = Path(r'C:\Users\Jonathan Paredes\Documents\Prime\data')
WOOSTER = PRIME / 'attachments/19ed3997c5f092c5/151 Wooster Street_CD_021026.pdf'
ARCH = PRIME / 'attachments/1a0868efdec8b40a/251031_ Architectural_ Full Set.pdf'
GEOM = PRIME / 'plan_geometry'
only = sys.argv[sys.argv.index('--only') + 1] if '--only' in sys.argv else None

# hero set: page → (sheet number, title, class)
HERO = {
    1: ('ID-100', 'GENERAL SPECIFICATIONS AND PLANS', 'PLAN'), 2: ('ID-101', 'FRAMING PLAN', 'PLAN'),
    3: ('ID-102', 'FINISH PLAN', 'PLAN'), 4: ('ID-103', 'FURNITURE PLAN', 'PLAN'),
    5: ('ID-104', 'ELEVATIONS', 'ELEV'), 6: ('ID-105', 'ELEVATIONS', 'ELEV'),
    **{p: (f'ID-1{p - 1:02d}', 'ELEVATIONS AND DETAILS', 'ELEV') for p in range(7, 14)},
    14: ('ID-113', 'DOOR SCHEDULE', 'SCHED'),
}
HIRES = {2: 2.4, 3: 2.0, 4: 2.4, 5: 2.4, 6: 2.0, 7: 2.4, 14: 2.4}   # px per pt for the sheets the camera dives into
BASE = 1.25
# the second set (thumbnails only): page → class
ARCH_PAGES = {**{p: 'PLAN' for p in [1, 4, 5, 6, 7, 9, 10, 11, 12, 13, 15, 16, 17, 19, 50, 51, 52, 53, 54, 55, 56, 57]},
              **{p: 'ELEV' for p in [20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 45, 46, 47]},
              **{p: 'SCHED' for p in [43, 44]}}

def font(px, bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/' + ('ARIALNB.TTF' if bold else 'ARIALN.TTF'), max(6, int(px)))

def neutral_block(im, s, box, number, title):
    """White out the title block (box in pt) and draw a neutral one. s = px per pt."""
    x0, y0, x1, y1 = [v * s for v in box]
    d = ImageDraw.Draw(im)
    d.rectangle([x0, y0, x1, y1], fill='white')
    lw = max(1, int(1.2 * s)); ink = (30, 32, 36); grey = (110, 116, 122); light = (205, 208, 212)
    d.line([x0, y0, x0, y1], fill=ink, width=lw)
    w = x1 - x0; pad = 10 * s; y = y0 + 14 * s
    def row(label, value, y, size=7.5):
        d.text((x0 + pad, y), label, font=font(size * s), fill=grey)
        d.text((x1 - pad, y), value, font=font(size * s), fill=ink, anchor='ra')
        d.line([x0, y + 13 * s, x1, y + 13 * s], fill=light, width=max(1, int(.6 * s)))
    # stamp / seal area
    d.rectangle([x0 + pad, y, x1 - pad, y + 150 * s * w / (258 * s)], outline=light, width=max(1, int(.8 * s)))
    cx, cy, r = (x0 + x1) / 2, y + 75 * s * w / (258 * s), 42 * s * w / (258 * s)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=light, width=max(1, int(1 * s)))
    d.text((cx, cy), 'SEAL', font=font(8 * s), fill=light, anchor='mm')
    y += 160 * s * w / (258 * s)
    d.text((x0 + pad, y), 'INTERIOR FIT-OUT', font=font(12 * s, True), fill=ink); y += 18 * s
    d.text((x0 + pad, y), 'CONSTRUCTION DOCUMENTS', font=font(8 * s), fill=grey); y += 22 * s
    d.line([x0, y, x1, y], fill=ink, width=lw); y += 8 * s
    d.text((x0 + pad, y), 'REVISIONS', font=font(7 * s, True), fill=ink); y += 14 * s
    for i, (n, dt, t) in enumerate([('1', '01/20/2026', 'ISSUED FOR BID'), ('2', '02/10/2026', 'ADDENDUM 01')]):
        d.text((x0 + pad, y), f'{n}   {dt}   {t}', font=font(7 * s), fill=ink); y += 13 * s
    for i in range(4): d.line([x0 + pad, y + i * 13 * s, x1 - pad, y + i * 13 * s], fill=light, width=max(1, int(.6 * s)))
    yb = y1 - 150 * s
    d.line([x0, yb, x1, yb], fill=ink, width=lw)
    d.text((x0 + pad, yb + 6 * s), 'SHEET CONTENT', font=font(7 * s), fill=grey)
    d.text((x0 + pad, yb + 18 * s), title, font=font(9 * s, True), fill=ink)
    yr = yb + 36 * s
    for lab, val in [('DATE:', '01/20/2026'), ('SCALE:', 'AS SHOWN'), ('ISSUE:', 'FOR BID')]: row(lab, val, yr); yr += 15 * s
    bx0, by0 = x0 + pad * .6, yr + 4 * s
    d.rectangle([bx0, by0, x1 - pad * .6, y1 - 6 * s], outline=ink, width=max(1, int(.8 * s)))
    size = 40 * s
    while font(size, True).getlength(number) > (x1 - x0) - pad * 3: size *= .92
    d.text(((x0 + x1) / 2, (by0 + y1 - 6 * s) / 2 - 2 * s), number, font=font(size, True), fill=ink, anchor='mm')

def render(page, s, box, number, title, path, extra_white=()):
    pix = page.get_pixmap(matrix=pymupdf.Matrix(s, s), alpha=False)
    im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    d = ImageDraw.Draw(im)
    for b in extra_white: d.rectangle([v * s for v in b], fill='white')
    neutral_block(im, s, box, number, title)
    im.save(path, quality=90, optimize=True)
    return im.size

data = {'hero': [], 'arch': []}
doc = pymupdf.open(str(WOOSTER))
WB = (2309.5, 24.5, 2567, 1702)                   # title block of the hero set (pt)
for p, (no, title, cls) in HERO.items():
    page = doc[p - 1]; key = no.lower()
    entry = {'no': no, 'title': title, 'cls': cls, 'page': p, 'pt': [page.rect.width, page.rect.height], 'img': f'assets/real/{key}.jpg', 'thumb': f'assets/real/thumbs/{key}.jpg'}
    if only in (None, 'hero'):
        entry['px'] = render(page, BASE, WB, no, title, OUT / f'{key}.jpg')
        render(page, 640 / page.rect.width, WB, no, title, OUT / 'thumbs' / f'{key}.jpg')
        if p in HIRES:
            entry['hi'] = f'assets/real/{key}@hi.jpg'; entry['hiScale'] = HIRES[p]
            render(page, HIRES[p], WB, no, title, OUT / f'{key}@hi.jpg')
        print('hero', no)
    else:
        entry['px'] = [round(page.rect.width * BASE), round(page.rect.height * BASE)]
        if p in HIRES: entry['hi'] = f'assets/real/{key}@hi.jpg'; entry['hiScale'] = HIRES[p]
    entry['base'] = BASE
    # words outside the title block
    entry['words'] = [[w[4], round(w[0], 1), round(w[1], 1), round(w[2], 1), round(w[3], 1)] for w in page.get_text('words') if w[2] < WB[0]]
    # geometry computed by the product's 2D reconstruction
    g = GEOM / f'151_Wooster_Street_CD_021026_p{p}.json'
    if g.exists():
        G = json.loads(g.read_text())
        entry['geom'] = {
            'scale': (G.get('sheet_scale') or {}).get('ratio'),
            'walls': [[[round(a, 1), round(b, 1)] for a, b in w['polygon']] for w in G['walls'] if w['axis'][0][0] < WB[0]],
            'doors': [{'hinge': d['hinge'], 'open': d['open_end'], 'closed': d['closed_end'], 'r': d['radius_pt'], 'sweep': d['sweep_deg'], 'leaves': d['leaves']} for d in G['doors']],
            'rooms': [{'name': r['name'], 'outline': r['outline'], 'centroid': r['centroid'], 'area_pt2': r['area_pt2']} for r in G['rooms']],
            'dims': [{'text': d['text'], 'line': d['line'], 'bbox': d['text_bbox']} for d in G['dimensions'][:400]],
        }
    data['hero'].append(entry)

if only in (None, 'thumbs'):
    adoc = pymupdf.open(str(ARCH))
    AB = (2975, 30, 3140, 2392)
    for p, cls in sorted(ARCH_PAGES.items()):
        page = adoc[p - 1]
        # sheet number = largest text in the title strip
        spans = [s for b in page.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['bbox'][0] > AB[0] and s['text'].strip()]
        num = max(spans, key=lambda s: s['size'])['text'].strip() if spans else f'A{p:03d}'
        num = re.sub(r'^([A-Z]+)(\d)', r'\1-\2', num)
        s = 640 / page.rect.width
        render(page, s, AB, num, 'PLANS', OUT / 'thumbs' / f'arch-{p:02d}.jpg', extra_white=[(0, 2392, 3168, 2448), (0, 0, 3168, 28)])
        data['arch'].append({'no': num, 'cls': cls, 'page': p, 'thumb': f'assets/real/thumbs/arch-{p:02d}.jpg'})
        print('arch', p, num)
    (OUT / 'arch.json').write_text(json.dumps(data['arch']))
else:
    data['arch'] = json.loads((OUT / 'arch.json').read_text()) if (OUT / 'arch.json').exists() else []

(OUT / 'data.js').write_text('// generated by tools/prep.py\nexport const REAL = ' + json.dumps(data, separators=(',', ':')) + ';\n')
print('data.js', (OUT / 'data.js').stat().st_size // 1024, 'KB')
