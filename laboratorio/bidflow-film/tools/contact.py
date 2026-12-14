# Contact sheet of every page of a PDF (for picking real sheets). python contact.py <pdf> <out.jpg> [cols]
import sys, pypdfium2 as pdfium
from PIL import Image, ImageDraw
pdf, out = sys.argv[1], sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 6
doc = pdfium.PdfDocument(pdf); W, H = 400, 300; tiles = []
for i in range(len(doc)):
    pg = doc[i]; w, h = pg.get_size(); im = pg.render(scale=W / max(w, h) * 1.0).to_pil().convert('RGB')
    t = Image.new('RGB', (W, H + 18), 'white'); t.paste(im, (0, 0)); ImageDraw.Draw(t).text((4, H + 3), f'p{i+1}', fill='red'); tiles.append(t)
rows = (len(tiles) + cols - 1) // cols; sheet = Image.new('RGB', (cols * W, rows * (H + 18)), 'gray')
for i, t in enumerate(tiles): sheet.paste(t, ((i % cols) * W, (i // cols) * (H + 18)))
sheet.save(out, quality=82); print(len(tiles))
