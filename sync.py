#!/usr/bin/env python3
"""
Sync built static portfolio pieces from the separate DawnSpark (Reading) and
FloatingAlgebra (Mathematics) repositories into this root hub repo.

Usage:
    python3 sync.py
"""
import os
import re
import shutil

HUB_DIR = os.path.dirname(os.path.abspath(__file__))
READING_SRC = "/Users/robertsperry/dev/iOS/DawnSpark/Web/Portfolio"
MATH_SRC = "/Users/robertsperry/dev/FloatingAlgebra/p1-core/dist"

READING_DIRS = ("phonicspark", "web-port", "explorer", "browser")

BACK_LINK_STYLE = (
    '<style>.portfolio-back{display:inline-block;margin:0 0 10px;font-size:13px;'
    'font-weight:500;color:#526072;text-decoration:none;font-family:-apple-system,'
    'BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif}.portfolio-back:hover{'
    'color:#165dba;text-decoration:underline;text-underline-offset:3px}</style>'
)
BACK_LINK_HTML = '<a class="portfolio-back" href="../index.html">&larr; Portfolio</a>'


def ignore_junk(_dir, names):
    return [n for n in names if n == ".DS_Store"]


def copy_clean_dir(src, dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=ignore_junk)


def inject_back_link(path, anchor_tag):
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()
    if 'class="portfolio-back"' in html:
        return
    html = html.replace("</head>", f"  {BACK_LINK_STYLE}\n</head>", 1)
    html = html.replace(anchor_tag, f"{anchor_tag}\n      {BACK_LINK_HTML}", 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)


def rewrite_math_back_links(math_dir):
    for name in ("floating-algebra.html", "visual-proofs.html", "ifs-julia.html"):
        path = os.path.join(math_dir, name)
        if not os.path.exists(path):
            continue
        with open(path, "r", encoding="utf-8") as f:
            html = f.read()
        # Point back-links from math/*.html up to the unified root ../index.html.
        updated = re.sub(
            r'href="\./index\.html"',
            'href="../index.html"',
            html,
        )
        with open(path, "w", encoding="utf-8") as f:
            f.write(updated)


def main():
    print("Syncing Reading (DawnSpark)...")
    for sub in READING_DIRS:
        src = os.path.join(READING_SRC, sub)
        dst = os.path.join(HUB_DIR, sub)
        if not os.path.isdir(src):
            raise FileNotFoundError(f"Missing Reading directory: {src}")
        copy_clean_dir(src, dst)
        print(f"  synced ./{sub}/")

    # Add quiet ← Portfolio back-links to standalone reading tools
    inject_back_link(os.path.join(HUB_DIR, "web-port", "index.html"), "<main>")
    inject_back_link(os.path.join(HUB_DIR, "explorer", "phonics_explorer.html"), "<header>")
    inject_back_link(os.path.join(HUB_DIR, "browser", "phonics_word_browser.html"), "<header>")

    print("Syncing Mathematics (FloatingAlgebra)...")
    if not os.path.isdir(MATH_SRC):
        raise FileNotFoundError(f"Missing Math dist directory: {MATH_SRC}")
    math_dst = os.path.join(HUB_DIR, "math")
    copy_clean_dir(MATH_SRC, math_dst)
    # Remove the old math-only index.html so the root hub index.html is the single TOC.
    math_index = os.path.join(math_dst, "index.html")
    if os.path.exists(math_index):
        os.remove(math_index)
    rewrite_math_back_links(math_dst)
    print("  synced ./math/")

    print("Done! Open index.html or push to GitHub Pages.")


if __name__ == "__main__":
    main()
