#!/usr/bin/env python3
"""Sync prompt files into index.html using HTML comment markers.

Keeps prompts/rule.md, prompts/system-prompt.md, and prompts/short.md as the
single source of truth for the copy-paste blocks on index.html.
Zero external dependencies.
"""

from __future__ import annotations

import argparse
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX_PATH = ROOT / "index.html"

SECTIONS: list[tuple[str, pathlib.Path]] = [
    ("rule", ROOT / "prompts" / "rule.md"),
    ("system-prompt", ROOT / "prompts" / "system-prompt.md"),
    ("short", ROOT / "prompts" / "short.md"),
]


def extract_prompt_body(path: pathlib.Path) -> str:
    text = path.read_text(encoding="utf-8")
    if "---\n\n" not in text:
        raise ValueError(f"Expected '---' separator in {path}")
    return text.split("---\n\n", 1)[1].strip()


def render_html(current_html: str) -> str:
    updated = current_html
    for marker, source_path in SECTIONS:
        body = html.escape(extract_prompt_body(source_path), quote=False)
        pattern = re.compile(
            rf"(<!-- BEGIN:{re.escape(marker)} -->\n<pre>).*?(</pre>\n<!-- END:{re.escape(marker)} -->)",
            re.S,
        )
        if not pattern.search(updated):
            raise ValueError(f"Missing markers for '{marker}' in {INDEX_PATH}")
        updated = pattern.sub(lambda m: f"{m.group(1)}{body}{m.group(2)}", updated, count=1)
    return updated


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Sync prompts/*.md into index.html (or verify parity with --check)."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if index.html is out of sync with prompts/*.md.",
    )
    args = parser.parse_args(argv)

    current = INDEX_PATH.read_text(encoding="utf-8")
    rendered = render_html(current)

    if args.check:
        if current != rendered:
            print(
                "Out of sync: index.html does not match prompts/*.md. "
                "Run `python3 scripts/sync_site.py` to update it.",
                file=sys.stderr,
            )
            return 1
        print("OK: index.html is in sync with prompts/*.md.")
        return 0

    if current == rendered:
        print("Already in sync: no changes written to index.html.")
        return 0

    INDEX_PATH.write_text(rendered, encoding="utf-8")
    print("Updated index.html from prompts/*.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
