#!/usr/bin/env python3
"""
Összefűzi a index.html, styles.css, app.js, kb_bundle.js és pareto_data.js
fájlokat egyetlen önálló, offline is futtatható aramlastan_vizsgakeszito.html fájlba.
"""

from pathlib import Path
import re

def main():
    html_content = Path("index.html").read_text(encoding="utf-8")
    css_content = Path("styles.css").read_text(encoding="utf-8")
    
    # Adatfájlok beolvasása JS objektumokként
    kb_bundle_js = Path("data/kb_bundle.js").read_text(encoding="utf-8")
    pareto_js = Path("data/pareto_data.js").read_text(encoding="utf-8")
    app_js = Path("app.js").read_text(encoding="utf-8")

    # Külső script hivatkozások cseréje inline tag-ekre (str.replace a backslash-escape hibák elkerüléséhez)
    # 1. CSS cseréje <style> tagekre
    if '<link rel="stylesheet" href="styles.css" />' in html_content:
        html_content = html_content.replace(
            '<link rel="stylesheet" href="styles.css" />',
            f'<style>\n{css_content}\n</style>',
            1,
        )
    else:
        html_content = html_content.replace(
            '<link rel="stylesheet" href="styles.css">',
            f'<style>\n{css_content}\n</style>',
            1,
        )

    # 2. JS fájlok cseréje inline <script> tagekre
    html_content = html_content.replace(
        '<script src="data/kb_bundle.js"></script>',
        f'<script>\n{kb_bundle_js}\n</script>',
        1,
    )
    html_content = html_content.replace(
        '<script src="data/pareto_data.js"></script>',
        f'<script>\n{pareto_js}\n</script>',
        1,
    )
    html_content = html_content.replace(
        '<script src="app.js"></script>',
        f'<script>\n{app_js}\n</script>',
        1,
    )

    output_path = Path("aramlastan_vizsgakeszito.html")
    output_path.write_text(html_content, encoding="utf-8")
    
    print(f"Siker! Offline egyfile-os app generálva: {output_path.resolve()} ({output_path.stat().st_size:,} bájt)")

if __name__ == "__main__":
    main()
