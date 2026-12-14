#!/usr/bin/env python3
"""Count prose blocks in a Markdown introduction. Never edits or evaluates prose."""
import argparse
import re
import sys
from pathlib import Path

HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
INTRO = re.compile(r"(?:\d+[.)、]?\s*)?(?:introduction|intro|引言|绪论|前言)\s*[:：]?", re.I)


def paragraphs(text, fragment=False):
    """Extract blank-line separated paragraphs, ignoring ATX headings and code."""
    depth = 7 if fragment else None
    fence = ""
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if fence:
            if stripped.startswith(fence) and not stripped.strip(fence[0]):
                fence = ""
            continue
        code = re.match(r"^(\x60{3,}|~{3,})", stripped)
        if code:
            fence = code[1]
            lines.append("")
            continue
        heading = HEADING.match(stripped)
        if heading:
            level = len(heading[1])
            if depth is None and INTRO.fullmatch(heading[2].strip("*_ ")):
                depth = level
            elif depth is not None and level <= depth and not fragment:
                break
            lines.append("")
        elif depth is not None:
            lines.append(stripped)
    if depth is None:
        raise ValueError("No Markdown introduction heading. For introduction-only text use --fragment.")
    blocks = [p.strip() for p in re.split(r"\n{2,}", "\n".join(lines)) if p.strip()]
    if not blocks:
        raise ValueError("No introduction prose found.")
    return blocks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="UTF-8 Markdown, or - for stdin")
    parser.add_argument("--fragment", action="store_true", help="Input consists only of the introduction")
    args = parser.parse_args()
    try:
        text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8-sig")
        blocks = paragraphs(text, args.fragment)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Introduction: {len(blocks)} paragraphs (maximum 4)")
    for i, block in enumerate(blocks, 1):
        print(f"  {i}. {block.splitlines()[0][:70]}")
    if len(blocks) > 4:
        print("Over four paragraphs. Check the highlighted openings and regroup related arguments.")


if __name__ == "__main__":
    main()
