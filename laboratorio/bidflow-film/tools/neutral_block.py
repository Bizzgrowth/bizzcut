from PIL import Image, ImageDraw, ImageFont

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

