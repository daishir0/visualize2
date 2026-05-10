#!/usr/bin/env python
"""
Render a D2 (.d2) file to SVG / PNG / PDF.

Strategy:
  1. If a local `d2` binary is on PATH → use it (fastest, offline).
  2. Otherwise fall back to Kroki public service.

PDF is converted from SVG using cairosvg.

Usage:
    render_d2.py <input.d2> [--out <basename>] [--formats svg,png,pdf]
"""
from pathlib import Path
import argparse
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request

KROKI = "https://kroki.io/d2"
UA = "visualize2/render_d2.py"


def _kroki(src_text: str, fmt: str, retries: int = 3, timeout: int = 60) -> bytes:
    url = f"{KROKI}/{fmt}"
    body = src_text.encode("utf-8")
    last_err = None
    for i in range(retries):
        try:
            req = urllib.request.Request(
                url, data=body, method="POST",
                headers={"Content-Type": "text/plain", "User-Agent": UA, "Accept": "*/*"},
            )
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except (urllib.error.URLError, TimeoutError) as e:
            last_err = e
            print(f"  kroki retry {i+1}: {e}", file=sys.stderr)
            time.sleep(2 + i * 2)
    raise RuntimeError(f"All {retries} attempts failed: {last_err}")


def _local_d2(src_path: Path, out_path: Path) -> bytes:
    # d2 outputs SVG by default. Use --layout=elk if the user has it.
    proc = subprocess.run(
        ["d2", str(src_path), str(out_path)],
        check=True, capture_output=True,
    )
    return out_path.read_bytes()


def render(src_text: str, src_path: Path, fmt: str) -> bytes:
    if shutil.which("d2") and fmt in ("svg", "png"):
        # use local binary by writing to a temp file
        tmp_out = src_path.with_suffix(f".__tmp.{fmt}")
        try:
            data = _local_d2(src_path, tmp_out)
            return data
        finally:
            try: tmp_out.unlink()
            except FileNotFoundError: pass
    return _kroki(src_text, fmt)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("input", help="Path to .d2 source")
    p.add_argument("--out", help="Output basename (default: input stem)")
    p.add_argument("--formats", default="svg,png,pdf")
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
        svg_bytes = render(text, src, "svg")
        if "svg" in formats:
            (base.with_suffix(".svg")).write_bytes(svg_bytes)
        print(f"ok ({len(svg_bytes)} B)")

    if "png" in formats:
        print(f"→ PNG ...", end=" ", flush=True)
        png = render(text, src, "png")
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
