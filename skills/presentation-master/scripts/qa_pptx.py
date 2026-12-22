#!/usr/bin/env python3
"""
Automated QA Gate for Presentation Master PPTX decks.
Runs:
  1. `officecli validate <deck.pptx>`
  2. `officecli view <deck.pptx> issues`
  3. Optionally exports HTML preview + PNG screenshot for visual inspection.

Usage:
    python qa_pptx.py deck.pptx [--preview-dir ./qa_preview]
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd):
    return subprocess.run(cmd, text=True, capture_output=True, encoding="utf-8")


def find_browser():
    for c in [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        shutil.which("google-chrome"),
        shutil.which("msedge"),
    ]:
        if c and os.path.exists(c):
            return c
    return None


def main():
    parser = argparse.ArgumentParser(description="Validate and inspect PPTX quality via officecli")
    parser.add_argument("pptx", type=Path, help="Path to .pptx file")
    parser.add_argument("--preview-dir", type=Path, default=None, help="Optional dir to save HTML/PNG preview")
    args = parser.parse_args()

    if not args.pptx.exists():
        print(f"Error: file not found: {args.pptx}", file=sys.stderr)
        sys.exit(1)

    print("=== 1. SCHEMA VALIDATION ===")
    v = run(["officecli", "validate", str(args.pptx)])
    print(v.stdout.strip())
    if v.returncode != 0:
        print(v.stderr.strip(), file=sys.stderr)

    print("\n=== 2. LAYOUT & OVERFLOW ISSUES ===")
    iss = run(["officecli", "view", str(args.pptx), "issues"])
    print(iss.stdout.strip())

    has_issues = "Found 0 issue(s)" not in iss.stdout

    if args.preview_dir:
        args.preview_dir.mkdir(parents=True, exist_ok=True)
        html_out = args.preview_dir / f"{args.pptx.stem}_preview.html"
        h = run(["officecli", "view", str(args.pptx), "html"])
        html_out.write_text(h.stdout, encoding="utf-8")
        print(f"\nSaved HTML preview: {html_out}")

        browser = find_browser()
        if browser:
            png_out = args.preview_dir / f"{args.pptx.stem}_preview.png"
            subprocess.run(
                [
                    browser,
                    "--headless=new",
                    "--disable-gpu",
                    "--hide-scrollbars",
                    "--window-size=1280,2400",
                    f"--screenshot={str(png_out.resolve())}",
                    html_out.resolve().as_uri(),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            print(f"Saved PNG preview:  {png_out}")

    if v.returncode != 0 or has_issues:
        sys.exit(2)
    print("\nALL QA GATES PASSED (0 errors, 0 issues).")


if __name__ == "__main__":
    main()
