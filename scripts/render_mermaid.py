#!/usr/bin/env python
"""
Render a Mermaid (.mmd) file to SVG / PNG / PDF.

Tries (in order):
  1. local `mmdc` (mermaid-cli) if on PATH — fastest, offline
  2. mermaid.ink public service (GET, base64url-encoded source)
  3. Kroki public service (POST, raw source)

PDF is converted from SVG via cairosvg.

Usage:
    render_mermaid.py <input.mmd> [--out <basename>] [--formats svg,png,pdf]
"""
from pathlib import Path
import argparse
import base64
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request

UA = "visualize2/render_mermaid.py"
MERMAID_INK = "https://mermaid.ink"
KROKI = "https://kroki.io/mermaid"


def _b64url(s: str) -> str:
    return base64.urlsafe_b64encode(s.encode("utf-8")).rstrip(b"=").decode("ascii")


def _http_get(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _http_post(url: str, body: bytes, timeout: int = 30) -> bytes:
    req = urllib.request.Request(
        url, data=body, method="POST",
        headers={"Content-Type": "text/plain", "User-Agent": UA, "Accept": "*/*"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def render_via_mmdc(src_path: Path, fmt: str) -> bytes:
    """Use local @mermaid-js/mermaid-cli if installed."""
    if not shutil.which("mmdc") or fmt not in ("svg", "png", "pdf"):
        return None
    out = src_path.with_suffix(f".__tmp.{fmt}")
    try:
        subprocess.run(
            ["mmdc", "-i", str(src_path), "-o", str(out)],
            check=True, capture_output=True,
        )
        return out.read_bytes()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    finally:
        try: out.unlink()
        except FileNotFoundError: pass


def render_via_mermaidink(src_text: str, fmt: str, retries: int = 2) -> bytes:
    enc = _b64url(src_text)
    # mermaid.ink: SVG → /svg/<enc>, PNG → /img/<enc>?type=png
    if fmt == "svg":
        url = f"{MERMAID_INK}/svg/{enc}"
    elif fmt == "png":
        url = f"{MERMAID_INK}/img/{enc}?type=png"
    else:
        return None
    last = None
    for i in range(retries):
        try:
            return _http_get(url, timeout=30)
        except (urllib.error.URLError, TimeoutError) as e:
            last = e
            print(f"  mermaid.ink retry {i+1}: {e}", file=sys.stderr)
            time.sleep(2 + i * 2)
    raise RuntimeError(f"mermaid.ink failed: {last}")


def render_via_kroki(src_text: str, fmt: str, retries: int = 2) -> bytes:
    last = None
    for i in range(retries):
        try:
            return _http_post(f"{KROKI}/{fmt}", src_text.encode("utf-8"), timeout=30)
        except (urllib.error.URLError, TimeoutError) as e:
            last = e
            print(f"  kroki retry {i+1}: {e}", file=sys.stderr)
            time.sleep(2 + i * 2)
    raise RuntimeError(f"kroki failed: {last}")


def render(src_text: str, src_path: Path, fmt: str) -> bytes:
    # Try local first
    data = render_via_mmdc(src_path, fmt)
    if data:
        return data
    # Try mermaid.ink (handles SVG/PNG natively)
    if fmt in ("svg", "png"):
        try:
            return render_via_mermaidink(src_text, fmt)
        except Exception as e:
            print(f"  mermaid.ink unavailable: {e}", file=sys.stderr)
    # Fall back to Kroki
    return render_via_kroki(src_text, fmt)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("--out")
    p.add_argument("--formats", default="svg,png,pdf")
    args = p.parse_args()

    src = Path(args.input)
    if not src.exists():
        print(f"input not found: {src}", file=sys.stderr); sys.exit(1)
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
