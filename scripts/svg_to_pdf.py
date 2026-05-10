#!/usr/bin/env python
"""
Convert an SVG file to PDF or PNG using cairosvg.

Usage:
    svg_to_pdf.py <input.svg> <output.pdf|.png> [--scale 2]
"""
import argparse
import sys
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("output")
    p.add_argument("--scale", type=float, default=1.0,
                   help="Scale factor for PNG output (default 1.0)")
    args = p.parse_args()

    src = Path(args.input)
    dst = Path(args.output)
    if not src.exists():
        print(f"input not found: {src}", file=sys.stderr); sys.exit(1)
    dst.parent.mkdir(parents=True, exist_ok=True)

    try:
        import cairosvg
    except ImportError:
        print("cairosvg not installed (pip install cairosvg)", file=sys.stderr)
        sys.exit(2)

    ext = dst.suffix.lower()
    if ext == ".pdf":
        cairosvg.svg2pdf(url=str(src), write_to=str(dst))
    elif ext == ".png":
        cairosvg.svg2png(url=str(src), write_to=str(dst), scale=args.scale)
    else:
        print(f"unsupported output extension: {ext} (use .pdf or .png)",
              file=sys.stderr)
        sys.exit(1)
    print(f"ok ({dst.stat().st_size} B) → {dst}")


if __name__ == "__main__":
    main()
