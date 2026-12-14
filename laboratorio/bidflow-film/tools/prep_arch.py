# Thumbnails of the base-building set with pypdfium2 (fast on heavy vector pages); neutral title block.
#   "C:\Users\Jonathan Paredes\Documents\Prime\.venv\Scripts\python.exe" tools/prep_arch.py
import json, re, importlib.util
from pathlib import Path
import pypdfium2 as pdfium
from PIL import ImageDraw

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('nb', HERE / 'neutral_block.py'); nb = importlib.util.module_from_spec(spec); spec.loader.exec_module(nb)
OUT = HERE.parent / 'assets/real'
ARCH = r'C:\Users\Jonathan Paredes\Documents\Prime\data\attachments\1a0868efdec8b40a\251031_ Architectural_ Full Set.pdf'
PAGES = {**{p: 'PLAN' for p in [1, 4, 5, 6, 7, 9, 10, 11, 12, 13, 15, 16, 17, 19, 50, 51, 52, 53, 54, 55, 56, 57]},
         **{p: 'ELEV' for p in [20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 45, 46, 47]},
         **{p: 'SCHED' for p in [43, 44]}}
AB = (2975, 30, 3140, 2392)
doc = pdfium.PdfDocument(ARCH); out = []; seq = {'PLAN': 100, 'ELEV': 400, 'SCHED': 600}
for p, cls in sorted(PAGES.items()):
    pg = doc[p - 1]; w, h = pg.get_size(); s = 640 / w
    txt = pg.get_textpage().get_text_bounded(left=AB[0], bottom=0, right=w, top=h * .12)   # PDF y is bottom-up
    m = re.findall(r'\b([A-Z]{1,2}-?\d{2,3}(?:\.\d)?)\b', txt or '')
    seq[cls] += 1; num = f'A-{seq[cls]}'   # base-building sheets renumbered by discipline
    im = pg.render(scale=s).to_pil().convert('RGB')
    d = ImageDraw.Draw(im); d.rectangle([0, 2392 * s, w * s, h * s], fill='white'); d.rectangle([0, 0, w * s, 28 * s], fill='white')
    nb.neutral_block(im, s, AB, num, 'PLANS')
    im.save(OUT / 'thumbs' / f'arch-{p:02d}.jpg', quality=88)
    out.append({'no': num, 'cls': cls, 'page': p, 'thumb': f'assets/real/thumbs/arch-{p:02d}.jpg'}); print(p, num, flush=True)
(OUT / 'arch.json').write_text(json.dumps(out))
