#!/usr/bin/env python3
"""Add a brand logo onto the ID badge (nametag) of a character image.

Two modes:
  single : add_logo_to_badge.py --image in.png --logo logo.png --out out.png [--box x0,y0,x1,y1]
  batch  : add_logo_to_badge.py --manifest boxes.json --logo logo.png --out-dir final/

The badge box can be given manually (most reliable) or auto-detected with a
heuristic (white card near chest center, surrounded by a blue or dark frame).
"""
import argparse
import json
import os
import sys
from collections import deque

import numpy as np
from PIL import Image


def _components(mask):
    h, w = mask.shape
    lab = np.zeros((h, w), dtype=bool)
    comps = []
    ys, xs = np.where(mask)
    for y, x in zip(ys, xs):
        if lab[y, x]:
            continue
        q = deque([(y, x)])
        lab[y, x] = True
        pix = []
        while q:
            cy, cx = q.popleft()
            pix.append((cy, cx))
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ny, nx = cy + dy, cx + dx
                if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not lab[ny, nx]:
                    lab[ny, nx] = True
                    q.append((ny, nx))
        py = [p[0] for p in pix]
        px = [p[1] for p in pix]
        comps.append((min(px), min(py), max(px), max(py), len(pix)))
    return comps


def detect_badge_box(path, scale=2):
    """Return (x0, y0, x1, y1, frame) or None."""
    im = Image.open(path).convert("RGB")
    W, H = im.size
    small = im.resize((W // scale, H // scale))
    a = np.asarray(small).astype(int)
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    mx, mn = a.max(axis=2), a.min(axis=2)
    lum = (R + G + B) / 3.0
    white = (mn > 165) & ((mx - mn) < 32)
    blue = (B - R > 45) & (B > 120) & (R < 120) & (G < 160)
    dark = lum < 120
    h, w = white.shape
    best = None
    for x0, y0, x1, y1, area in _components(white):
        bw, bh = x1 - x0, y1 - y0
        if not (20 <= bw <= 95 and 20 <= bh <= 105):
            continue
        if not (0.55 <= bw / max(bh, 1) <= 1.6):
            continue
        cx = (x0 + x1) / 2.0 / w
        if not (0.42 <= cx <= 0.58):
            continue
        if not (int(h * 0.40) < y0 < int(h * 0.64)):
            continue
        xa, ya, xb, yb = max(0, x0 - 5), max(0, y0 - 5), min(w - 1, x1 + 5), min(h - 1, y1 + 5)

        def ring_mean(m):
            parts = [m[ya:yb + 1, xa:x0], m[ya:yb + 1, x1 + 1:xb + 1],
                     m[ya:y0, x0:x1 + 1], m[y1 + 1:yb + 1, x0:x1 + 1]]
            parts = [p for p in parts if p.size]
            return float(np.mean([p.mean() for p in parts])) if parts else 0.0

        fb, fd = ring_mean(blue), ring_mean(dark)
        if fb > 0.4 or fd > 0.4:
            frame = "blue" if fb >= fd else "silver"
            score = max(fb, fd) * area
            if best is None or score > best[0]:
                best = (score, x0 * scale, y0 * scale, (x1 + 1) * scale, (y1 + 1) * scale, frame)
    if best is None:
        return None
    return best[1], best[2], best[3], best[4], best[5]


def inner_card_rect(box, frame):
    """Shrink the detected badge box to the printable white card area."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    if frame == "blue":
        return (x0 + 0.10 * w, y0 + 0.10 * h, x1 - 0.10 * w, y1 - 0.10 * h)
    # silver frame: box includes the clip on top, card sits lower
    return (x0 + 0.09 * w, y0 + 0.30 * h, x1 - 0.09 * w, y1 - 0.09 * h)


def _shade_logo(logo, card_rgb, blend=0.65):
    """Tint the logo with the card's own shading so it sits on the paper."""
    size = logo.width
    card = np.asarray(card_rgb.resize((size, size), Image.BILINEAR)).astype(np.float32)
    lum = card.mean(axis=2)
    med = float(np.median(lum)) or 1.0
    shade = np.clip(lum / med, 0.78, 1.06)[:, :, None]
    arr = np.asarray(logo).astype(np.float32)
    arr[:, :, :3] = np.clip(arr[:, :, :3] * (1.0 - blend + blend * shade), 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


def add_logo(image_path, logo_path, out_path, box=None, frame=None, ratio=0.76, opacity=0.97):
    im = Image.open(image_path).convert("RGBA")
    if box is None:
        found = detect_badge_box(image_path)
        if found is None:
            raise RuntimeError(f"badge not found: {image_path}")
        x0, y0, x1, y1, auto_frame = found
        frame = frame or auto_frame
    else:
        x0, y0, x1, y1 = box
        frame = frame or "blue"
    ix0, iy0, ix1, iy1 = inner_card_rect((x0, y0, x1, y1), frame)
    iw, ih = ix1 - ix0, iy1 - iy0
    size = int(min(iw, ih) * ratio)
    logo = Image.open(logo_path).convert("RGBA")
    logo = logo.resize((size, size), Image.LANCZOS)
    if opacity < 1.0:
        r, g, b, a = logo.split()
        a = a.point(lambda v: int(v * opacity))
        logo = Image.merge("RGBA", (r, g, b, a))
    px = int(ix0 + (iw - size) / 2)
    py = int(iy0 + (ih - size) / 2)
    card = im.crop((px, py, px + size, py + size)).convert("RGB")
    logo = _shade_logo(logo, card)
    im.alpha_composite(logo, (px, py))
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    im.convert("RGB").save(out_path)
    return out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--image")
    ap.add_argument("--logo", required=True)
    ap.add_argument("--out")
    ap.add_argument("--box", help="x0,y0,x1,y1 in pixels (manual override)")
    ap.add_argument("--frame", choices=["blue", "silver"])
    ap.add_argument("--ratio", type=float, default=0.76)
    ap.add_argument("--manifest", help="JSON list of {image,out,box,frame}")
    ap.add_argument("--out-dir")
    args = ap.parse_args()
    if args.manifest:
        mpath = os.path.abspath(args.manifest)
        mbase = os.path.dirname(mpath)
        items = json.load(open(mpath, encoding="utf-8"))
        for it in items:
            box = tuple(it["box"]) if it.get("box") else None
            img = it["image"]
            if not os.path.isabs(img):
                img = os.path.join(mbase, img)
            out = it.get("out") or os.path.basename(img)
            if args.out_dir:
                out = os.path.join(args.out_dir, os.path.basename(out))
            elif not os.path.isabs(out):
                out = os.path.join(mbase, out)
            add_logo(img, args.logo, out, box=box, frame=it.get("frame"), ratio=args.ratio)
            print("ok", out)
        return
    if not (args.image and args.out):
        ap.error("--image and --out are required in single mode")
    box = tuple(int(v) for v in args.box.split(",")) if args.box else None
    print("ok", add_logo(args.image, args.logo, args.out, box=box, frame=args.frame, ratio=args.ratio))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001
        print("error:", exc, file=sys.stderr)
        sys.exit(1)
