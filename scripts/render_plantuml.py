#!/usr/bin/env python
"""
Render a .puml file via the official plantuml.com server.
Outputs SVG / PNG / PDF (PDF via cairosvg from the SVG).

Usage:
    render_plantuml.py <input.puml> [--out <basename>] [--formats svg,png,pdf]

The encoding is the standard PlantUML one: zlib raw deflate + custom base64
alphabet. No Java / no plantuml.jar / no Kroki needed.
"""
from pathlib import Path
import argparse
import sys
import time
import urllib.error
import urllib.request
import zlib

SERVER = "https://www.plantuml.com/plantuml"
UA = "visualize2/render_plantuml.py"
ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"


def _enc6(b: int) -> str:
    return ALPHABET[b & 0x3F]


def _append3(b1: int, b2: int, b3: int) -> str:
    c1 = b1 >> 2
    c2 = ((b1 & 0x3) << 4) | (b2 >> 4)
    c3 = ((b2 & 0xF) << 2) | (b3 >> 6)
    c4 = b3 & 0x3F
    return _enc6(c1) + _enc6(c2) + _enc6(c3) + _enc6(c4)


def plantuml_encode(text: str) -> str:
    raw = text.encode("utf-8")
    comp = zlib.compress(raw, 9)
    deflated = comp[2:-4]  # strip zlib header + adler32
    out = []
    i = 0
    while i < len(deflated):
        b1 = deflated[i]
        b2 = deflated[i + 1] if i + 1 < len(deflated) else 0
        b3 = deflated[i + 2] if i + 2 < len(deflated) else 0
        out.append(_append3(b1, b2, b3))
        i += 3
    return "".join(out)


def render(src_text: str, fmt: str, retries: int = 3, timeout: int = 60) -> bytes:
    enc = plantuml_encode(src_text)
    url = f"{SERVER}/{fmt}/{enc}"
    last_err = None
    for i in range(retries):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": UA, "Accept": "*/*"}
            )
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except (urllib.error.URLError, TimeoutError) as e:
            last_err = e
            print(f"  retry {i+1}: {e}", file=sys.stderr)
            time.sleep(2 + i * 2)
    raise RuntimeError(f"All {retries} attempts failed: {last_err}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("input", help="Path to .puml source file")
    p.add_argument("--out", help="Output basename (default: input stem)")
    p.add_argument("--formats", default="svg,png,pdf",
                   help="Comma-separated formats (svg,png,pdf)")
    args = p.parse_args()

    src = Path(args.input)
    if not src.exists():
        print(f"input not found: {src}", file=sys.stderr)
        sys.exit(1)
    text = src.read_text(encoding="utf-8")
    base = Path(args.out) if args.out else src.with_suffix("")
    base.parent.mkdir(parents=True, exist_ok=True)

    formats = [f.strip().lower() for f in args.formats.split(",") if f.strip()]
    svg_bytes = None

    if "svg" in formats or "pdf" in formats:
        print(f"→ SVG ...", end=" ", flush=True)
        svg_bytes = render(text, "svg")
        if "svg" in formats:
            (base.with_suffix(".svg")).write_bytes(svg_bytes)
        print(f"ok ({len(svg_bytes)} B)")

    if "png" in formats:
        print(f"→ PNG ...", end=" ", flush=True)
        png = render(text, "png")
        (base.with_suffix(".png")).write_bytes(png)
        print(f"ok ({len(png)} B)")

    if "pdf" in formats:
        print(f"→ PDF (cairosvg) ...", end=" ", flush=True)
        try:
            import cairosvg
        except ImportError:
            print("FAILED: cairosvg not installed (pip install cairosvg)")
            sys.exit(2)
        cairosvg.svg2pdf(bytestring=svg_bytes,
                         write_to=str(base.with_suffix(".pdf")))
        print(f"ok ({(base.with_suffix('.pdf')).stat().st_size} B)")


if __name__ == "__main__":
    main()
