#!/usr/bin/env python3
"""Build a labeled contact sheet from a list of images.

Usage:
  python contact_sheet.py --out sheet.png --cols 4 --thumb 512x768 img1.png img2.png ...
  python contact_sheet.py --out sheet.png --dir assets/snishop/nish --pattern "*.png"
"""
import argparse
import glob
import os

from PIL import Image, ImageDraw


def build(paths, out, cols=4, thumb=(360, 540), labels=False, bg="white"):
    tw, th = thumb
    rows = (len(paths) + cols - 1) // cols
    label_h = 22 if labels else 0
    sheet = Image.new("RGB", (cols * tw, rows * (th + label_h)), bg)
    draw = ImageDraw.Draw(sheet)
    for i, p in enumerate(paths):
        im = Image.open(p).convert("RGB")
        im.thumbnail((tw, th), Image.LANCZOS)
        cx = (i % cols) * tw + (tw - im.width) // 2
        cy = (i // cols) * (th + label_h) + (th - im.height) // 2
        sheet.paste(im, (cx, cy))
        if labels:
            name = os.path.splitext(os.path.basename(p))[0]
            draw.text(((i % cols) * tw + 6, (i // cols) * (th + label_h) + th + 4), name, fill=(40, 40, 40))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    if out.lower().endswith((".jpg", ".jpeg")):
        sheet.save(out, quality=92, subsampling=0)
    else:
        sheet.save(out, optimize=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--thumb", default="360x540")
    ap.add_argument("--labels", action="store_true")
    ap.add_argument("--dir")
    ap.add_argument("--pattern", default="*.png")
    ap.add_argument("images", nargs="*")
    args = ap.parse_args()
    paths = list(args.images)
    if args.dir:
        paths += sorted(glob.glob(os.path.join(args.dir, args.pattern)))
    if not paths:
        ap.error("no images given")
    tw, th = (int(v) for v in args.thumb.lower().split("x"))
    print("ok", build(paths, args.out, cols=args.cols, thumb=(tw, th), labels=args.labels))


if __name__ == "__main__":
    main()
