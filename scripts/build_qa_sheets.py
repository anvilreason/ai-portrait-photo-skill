#!/usr/bin/env python3
"""
Build numbered contact-sheet overview grids + 100% eye-zone zoom QA sheets for portrait sets.
Requires Pillow (`pip install pillow`).
"""

import argparse
import glob
import math
import os
from PIL import Image, ImageDraw, ImageFont


def load_font(size: int):
    for fp in (
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ):
        if os.path.exists(fp):
            try:
                return ImageFont.truetype(fp, size)
            except Exception:
                pass
    return ImageFont.load_default()


def build_contact_sheet(images: list[str], out_path: str, cols: int = 3):
    tw, th, gap, pad = 720, 960, 20, 30
    rows = math.ceil(len(images) / cols)
    canvas = Image.new("RGB", (pad * 2 + tw * cols + gap * (cols - 1), pad * 2 + th * rows + gap * (rows - 1)), (244, 244, 244))
    draw = ImageDraw.Draw(canvas)
    font = load_font(40)

    for idx, p in enumerate(images):
        r, c = divmod(idx, cols)
        x, y = pad + c * (tw + gap), pad + r * (th + gap)
        with Image.open(p) as im:
            canvas.paste(im.convert("RGB").resize((tw, th), Image.Resampling.LANCZOS), (x, y))
        tag = os.path.basename(p)[:2]
        draw.rounded_rectangle([x + 18, y + 18, x + 110, y + 78], radius=12, fill=(18, 18, 18))
        draw.text((x + 34, y + 26), tag, fill=(255, 255, 255), font=font)

    canvas.save(out_path, "JPEG", quality=92)
    print(f"Saved contact sheet ({len(images)} images) -> {out_path}")


def build_eye_qa_sheets(images: list[str], out_dir: str):
    ew, eh, gap, pad = 850, 850, 16, 20
    font = load_font(34)
    chunks = [images[i : i + 9] for i in range(0, len(images), 9)]
    for sidx, batch in enumerate(chunks, 1):
        cols = 3
        rows = math.ceil(len(batch) / cols)
        canvas = Image.new("RGB", (pad * 2 + ew * cols + gap * (cols - 1), pad * 2 + eh * rows + gap * (rows - 1)), (20, 20, 20))
        draw = ImageDraw.Draw(canvas)
        for idx, p in enumerate(batch):
            r, c = divmod(idx, cols)
            x, y = pad + c * (ew + gap), pad + r * (eh + gap)
            fn = os.path.basename(p)
            with Image.open(p) as im:
                im = im.convert("RGB")
                w, h = im.size
                is_full = any(k in fn.lower() for k in ("fullbody", "wide", "sitting"))
                box = (int(w * 0.28), int(h * 0.08), int(w * 0.72), int(h * 0.42)) if is_full else (int(w * 0.16), int(h * 0.08), int(w * 0.84), int(h * 0.56))
                canvas.paste(im.crop(box).resize((ew, eh), Image.Resampling.LANCZOS), (x, y))
            draw.rounded_rectangle([x + 12, y + 12, x + 360, y + 58], radius=10, fill=(20, 120, 75))
            draw.text((x + 22, y + 18), fn[:20], fill=(255, 255, 255), font=font)
        out_p = os.path.join(out_dir, f"EyeQA_Sheet_{sidx}_of_{len(chunks)}.jpg")
        canvas.save(out_p, "JPEG", quality=93)
        print(f"Saved eye QA sheet -> {out_p}")


def main():
    parser = argparse.ArgumentParser(description="Build contact sheets and 100% eye-zone QA zoom grids.")
    parser.add_argument("--input-dir", required=True, help="Directory containing portrait .jpg/.png files")
    parser.add_argument("--out-dir", required=True, help="Directory to save QA sheets")
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    imgs = sorted(glob.glob(os.path.join(args.input_dir, "*.jpg")) + glob.glob(os.path.join(args.input_dir, "*.JPG")) + glob.glob(os.path.join(args.input_dir, "*.png")))
    if not imgs:
        raise FileNotFoundError(f"No images found in {args.input_dir}")

    build_contact_sheet(imgs, os.path.join(args.out_dir, "Overview_Grid.jpg"))
    build_eye_qa_sheets(imgs, args.out_dir)


if __name__ == "__main__":
    main()
