#!/usr/bin/env python3
"""
Render a standalone HTML/SVG visual into a crisp 2x Retina PNG (default 2400x1350)
using headless Chrome or Microsoft Edge.

Usage:
    python render_svg_visual.py input.html output.png [--width 1200] [--height 675] [--scale 2]
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def find_browser() -> str:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("msedge"),
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    raise FileNotFoundError("Neither Chrome nor Edge was found on this system.")


def main():
    parser = argparse.ArgumentParser(description="Render HTML/SVG visual to high-DPI PNG")
    parser.add_argument("input_html", type=Path, help="Input HTML file path")
    parser.add_argument("output_png", type=Path, help="Output PNG file path")
    parser.add_argument("--width", type=int, default=1200, help="Logical viewport width (default: 1200)")
    parser.add_argument("--height", type=int, default=675, help="Logical viewport height (default: 675)")
    parser.add_argument("--scale", type=int, default=2, help="Device scale factor (default: 2 -> 2400x1350)")
    args = parser.parse_args()

    if not args.input_html.exists():
        print(f"Error: input file not found: {args.input_html}", file=sys.stderr)
        sys.exit(1)

    args.output_png.parent.mkdir(parents=True, exist_ok=True)
    browser = find_browser()

    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--force-device-scale-factor={args.scale}",
        f"--window-size={args.width},{args.height}",
        f"--screenshot={str(args.output_png.resolve())}",
        args.input_html.resolve().as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"Rendered {args.output_png} ({args.width * args.scale}x{args.height * args.scale})")


if __name__ == "__main__":
    main()
