#!/usr/bin/env python3
"""Local pixel-art post-processor: exact color palette and integer-grid pixels.

Usage:
    python pixel_postprocess.py input.png -o out.png --grid 64 --colors 16 --scale 16
"""
import argparse
from PIL import Image


def pixelate(in_path: str, out_path: str, grid: int = 64, colors: int = 16, scale: int = 16) -> None:
    im = Image.open(in_path).convert("RGB")
    small = im.resize((grid, grid), Image.Resampling.NEAREST)
    quant = small.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    out = quant.resize((grid * scale, grid * scale), Image.Resampling.NEAREST)
    out.save(out_path)


def main() -> None:
    ap = argparse.ArgumentParser(description="Convert an image into strict-grid, limited-palette pixel art.")
    ap.add_argument("input")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--grid", type=int, default=64)
    ap.add_argument("--colors", type=int, default=16)
    ap.add_argument("--scale", type=int, default=16)
    args = ap.parse_args()
    if args.grid < 8 or args.colors < 2 or args.scale < 1:
        ap.error("grid >= 8, colors >= 2, scale >= 1 required")
    pixelate(args.input, args.out, args.grid, args.colors, args.scale)


if __name__ == "__main__":
    main()
