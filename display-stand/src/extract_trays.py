#!/usr/bin/env python3
"""Extract the 6 die-cut tray layouts (1:1 mm) and their banner images from STEND WOOD-150X50CM.pdf.

    python3 -I display-stand/src/extract_trays.py <pdf> <outdir>
Writes trays.json (cut-outs as SVG path data in tray-local mm, front edge = y 300) and banner images.
"""
import json, os, sys
import pymupdf as fitz

pdf, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
MM = 25.4 / 72
doc = fitz.open(pdf)
pg = doc[0]
dr = pg.get_drawings()
PURPLE = (0.44, 0.34, 0.56)
rnd = lambda c: tuple(round(v, 2) for v in c) if c else None
trays = [d for d in dr if rnd(d.get("fill")) == PURPLE]
trays.sort(key=lambda d: (round(d["rect"].y0 * MM / 300), d["rect"].x0))


def path_d(items, ox, oy):
    s = []
    cur = None
    for it in items:
        k = it[0]
        if k == "l":
            p1, p2 = it[1], it[2]
            if cur is None or abs(cur.x - p1.x) > 1e-3 or abs(cur.y - p1.y) > 1e-3:
                s.append(f"M{(p1.x*MM-ox):.2f},{(p1.y*MM-oy):.2f}")
            s.append(f"L{(p2.x*MM-ox):.2f},{(p2.y*MM-oy):.2f}")
            cur = p2
        elif k == "c":
            p1, c1, c2, p2 = it[1], it[2], it[3], it[4]
            if cur is None or abs(cur.x - p1.x) > 1e-3 or abs(cur.y - p1.y) > 1e-3:
                s.append(f"M{(p1.x*MM-ox):.2f},{(p1.y*MM-oy):.2f}")
            s.append(f"C{(c1.x*MM-ox):.2f},{(c1.y*MM-oy):.2f} {(c2.x*MM-ox):.2f},{(c2.y*MM-oy):.2f} {(p2.x*MM-ox):.2f},{(p2.y*MM-oy):.2f}")
            cur = p2
        elif k == "re":
            r = it[1]
            s.append(f"M{(r.x0*MM-ox):.2f},{(r.y0*MM-oy):.2f}h{r.width*MM:.2f}v{r.height*MM:.2f}h{-r.width*MM:.2f}Z")
            cur = None
        elif k == "qu":
            q = it[1]
            pts = [q.ul, q.ur, q.lr, q.ll]
            s.append("M" + " L".join(f"{(p.x*MM-ox):.2f},{(p.y*MM-oy):.2f}" for p in pts) + "Z")
            cur = None
    return " ".join(s) + ("Z" if s and not s[-1].endswith("Z") else "")


info = pg.get_image_info(xrefs=True)
result = []
for ti, t in enumerate(trays):
    r = t["rect"]
    ox, oy, tw, th = r.x0 * MM, r.y0 * MM, r.width * MM, r.height * MM
    cuts = []
    for d in dr:
        if d is t or rnd(d.get("fill")) not in ((0.97, 0.67, 0.68), (1.0, 1.0, 1.0), (1.0, 0.95, 0.0)):
            continue
        q = d["rect"]
        x0, y0, w, h = q.x0 * MM - ox, q.y0 * MM - oy, q.width * MM, q.height * MM
        if x0 < -1 or y0 < -1 or x0 + w > tw + 1 or y0 + h > th + 1:
            continue
        if w < 2 or h < 7:          # dimension tick / label text
            continue
        cuts.append(dict(x=round(x0, 2), y=round(y0, 2), w=round(w, 2), h=round(h, 2),
                         fill=rnd(d["fill"]), d=path_d(d["items"], ox, oy)))
    front = [th - (c["y"] + c["h"]) for c in cuts]
    fmin = min(front)
    for c, fd in zip(cuts, front):
        c["front_gap"] = round(fd, 2)
        c["tester"] = fd <= fmin + 6.0
    imgs = []
    for b in info:
        bb = fitz.Rect(b["bbox"])
        x0, y0, x1, y1 = bb.x0 * MM, bb.y0 * MM, bb.x1 * MM, bb.y1 * MM
        if y1 <= oy + 5 and y1 >= oy - 160 and x1 > ox and x0 < ox + tw:
            xref = b["xref"]
            pix = fitz.Pixmap(doc, xref)
            if pix.n - pix.alpha >= 4:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            sm = doc.extract_image(xref).get("smask", 0)
            if sm:
                pix = fitz.Pixmap(pix, fitz.Pixmap(doc, sm))
            sc = min(1.0, 1400 / max(pix.width, 1))
            if sc < 1:
                pix = fitz.Pixmap(pix, int(pix.width * sc), int(pix.height * sc), None)
            name = f"tray{ti+1}_img{len(imgs)+1}." + ("png" if pix.alpha else "jpg")
            if pix.alpha:
                pix.save(os.path.join(out, name))
            else:
                pix.pil_save(os.path.join(out, name), quality=86) if hasattr(pix, "pil_save") else pix.save(os.path.join(out, name), jpg_quality=86)
            imgs.append(dict(file=name, x=round(x0 - ox, 1), y=round(y0 - oy, 1), w=round(x1 - x0, 1), h=round(y1 - y0, 1)))
    lab = [d for d in dr if rnd(d.get("color")) == (1.0, 1.0, 1.0) and abs(d["rect"].x0 * MM - ox - 0) < 600]
    result.append(dict(id=ti + 1, w=round(tw, 1), h=round(th, 1), page_xy=[round(ox, 1), round(oy, 1)],
                       tester_row_gap_mm=round(fmin, 1), cuts=cuts, images=imgs))
    print(f"tray {ti+1}: {tw:.1f} x {th:.1f} mm, cuts {len(cuts)} (testers {sum(c['tester'] for c in cuts)}), front gap {fmin:.1f}, images {len(imgs)}")
json.dump(result, open(os.path.join(out, "trays.json"), "w"), indent=1)
