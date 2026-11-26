#!/usr/bin/env python3
"""Diagnostic prose checker for Read Well.

Surfaces objective signals before Mode 2 editing or after drafting:
em-dash density, filler/clickbait phrases, stacked one-sentence paragraphs,
sentence-length variance (to catch robotic uniformity), and weak openers.
Never rewrites text; always judge signals in context. Zero dependencies.
"""

from __future__ import annotations

import argparse
import math
import pathlib
import re
import sys

FILLER_PATTERNS: list[tuple[str, str]] = [
    ("delve", r"\bdelv(?:e|es|ed|ing)\b"),
    ("tapestry", r"\btapestr(?:y|ies)\b"),
    ("landscape", r"\blandscape\b"),
    ("robust", r"\brobust(?:ly|ness)?\b"),
    ("leverage", r"\bleverag(?:e|es|ed|ing)\b"),
    ("navigate", r"\bnavigat(?:e|es|ed|ing)\b"),
    ("underscore", r"\bunderscor(?:e|es|ed|ing)\b"),
    ("seamless", r"\bseamless(?:ly)?\b"),
    ("in today's world", r"\bin today['’]s (?:world|fast-paced)\b"),
    ("it is important to note", r"\bit(?:'s| is) important to note\b"),
    ("a wide range of", r"\ba wide range of\b"),
    ("empty intensifier", r"\b(?:very|really|incredibly)\s+[a-z]+\b"),
]

CLICKBAIT_PATTERNS: list[tuple[str, str]] = [
    ("Here's the catch", r"\bhere['’]s the (?:catch|thing|truth|secret)\b"),
    ("Most people get this wrong", r"\bmost (?:people|teams|engineers) (?:think|get this wrong)\b"),
    ("Read that again", r"\bread that again\b"),
    ("Let that sink in", r"\blet that sink in\b"),
    ("Summary interjection", r"\b(?:bottom line|in a nutshell|that['’]s the whole story|and that['’]s it)\b"),
    ("Not X. Y. slogan", r"\bit(?:'s| is) not [^.!?]{2,40}\.\s+it(?:'s| is) [^.!?]{2,40}\."),
]

WEAK_OPENER_RE = re.compile(r"^\s*there (?:is|are|was|were)\b", re.I)
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"'(\[])")
WORD_RE = re.compile(r"[A-Za-z0-9']+")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")


def strip_frontmatter_and_code(lines: list[str]) -> list[tuple[int, str]]:
    """Return (1-based line_no, text) excluding YAML frontmatter and fenced code."""
    kept: list[tuple[int, str]] = []
    in_frontmatter = False
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if idx == 1 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            continue
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        kept.append((idx, raw))
    return kept


def clean_inline(text: str) -> str:
    text = INLINE_CODE_RE.sub("CODE", text)
    text = MD_LINK_RE.sub(r"\1", text)
    return text.strip()


def extract_paragraphs(kept: list[tuple[int, str]]) -> list[tuple[int, str]]:
    """Group non-heading, non-table, non-list prose lines into paragraphs."""
    paragraphs: list[tuple[int, str]] = []
    buf: list[str] = []
    start_line = 0

    def flush() -> None:
        nonlocal buf, start_line
        if buf:
            paragraphs.append((start_line, " ".join(buf)))
            buf = []
            start_line = 0

    for line_no, raw in kept:
        s = raw.strip()
        if (
            not s
            or s.startswith("#")
            or s.startswith("|")
            or s.startswith(">")
            or re.match(r"^[-*+]\s+", s)
            or re.match(r"^\d+\.\s+", s)
            or re.match(r"^\*\*[^*]+\*\*:?$", s)
            or s == "---"
        ):
            flush()
            continue
        if not buf:
            start_line = line_no
        buf.append(s)

    flush()
    return paragraphs


def split_sentences(paragraph: str) -> list[str]:
    cleaned = clean_inline(paragraph)
    parts = [p.strip() for p in SENTENCE_SPLIT_RE.split(cleaned) if p.strip()]
    return parts if parts else ([cleaned] if cleaned else [])


def analyze(text: str, label: str) -> str:
    raw_lines = text.splitlines()
    kept = strip_frontmatter_and_code(raw_lines)
    paragraphs = extract_paragraphs(kept)

    filler_hits: list[tuple[int, str, str]] = []
    hook_hits: list[tuple[int, str, str]] = []
    weak_openers: list[tuple[int, str]] = []
    em_dash_total = 0
    dense_em_paragraphs: list[tuple[int, int]] = []

    for line_no, raw in kept:
        cleaned = clean_inline(raw)
        em_dash_total += raw.count("\u2014")
        for name, pat in FILLER_PATTERNS:
            for m in re.finditer(pat, cleaned, re.I):
                filler_hits.append((line_no, name, m.group(0)))
        for name, pat in CLICKBAIT_PATTERNS:
            for m in re.finditer(pat, cleaned, re.I):
                hook_hits.append((line_no, name, m.group(0)))

    sentence_lengths: list[int] = []
    single_sentence_runs: list[tuple[int, int]] = []
    run_start: int | None = None
    run_len = 0

    for start_line, para in paragraphs:
        em_count = para.count("\u2014")
        if em_count > 1:
            dense_em_paragraphs.append((start_line, em_count))
        if WEAK_OPENER_RE.match(para):
            weak_openers.append((start_line, para[:72]))

        sents = split_sentences(para)
        for s in sents:
            wc = len(WORD_RE.findall(s))
            if wc > 0:
                sentence_lengths.append(wc)

        if len(sents) == 1:
            if run_start is None:
                run_start = start_line
            run_len += 1
        else:
            if run_start is not None and run_len >= 3:
                single_sentence_runs.append((run_start, run_len))
            run_start = None
            run_len = 0

    if run_start is not None and run_len >= 3:
        single_sentence_runs.append((run_start, run_len))

    out: list[str] = [f"Read Well check: {label}"]
    total_words = sum(sentence_lengths)
    out.append(
        f"Prose overview: {len(paragraphs)} paragraphs, "
        f"{len(sentence_lengths)} sentences, {total_words} words"
    )

    if len(sentence_lengths) >= 4:
        mean = total_words / len(sentence_lengths)
        var = sum((n - mean) ** 2 for n in sentence_lengths) / len(sentence_lengths)
        std = math.sqrt(var)
        cv = std / mean if mean else 0.0
        note = ""
        if cv < 0.28 and len(sentence_lengths) >= 6:
            note = " [low variance: check for robotic cadence]"
        out.append(
            f"Sentence length: avg {mean:.1f}w, range {min(sentence_lengths)}-{max(sentence_lengths)}w, "
            f"std {std:.1f}w (CV {cv:.2f}){note}"
        )

    out.append(f"Em dashes: {em_dash_total} total")
    for line_no, count in dense_em_paragraphs:
        out.append(f"  - L{line_no}: {count} em dashes in one paragraph")

    if filler_hits:
        out.append(f"Filler tells ({len(filler_hits)}):")
        for line_no, name, match in filler_hits:
            out.append(f"  - L{line_no}: [{name}] {match!r}")
    else:
        out.append("Filler tells: none")

    if hook_hits:
        out.append(f"Clickbait / hook tells ({len(hook_hits)}):")
        for line_no, name, match in hook_hits:
            out.append(f"  - L{line_no}: [{name}] {match!r}")
    else:
        out.append("Clickbait / hook tells: none")

    if single_sentence_runs:
        out.append("Stacked one-sentence paragraphs:")
        for line_no, length in single_sentence_runs:
            out.append(f"  - L{line_no}: {length} consecutive single-sentence paragraphs")

    if weak_openers:
        out.append("Weak-opener candidates (judge in context):")
        for line_no, snippet in weak_openers:
            out.append(f"  - L{line_no}: {snippet!r}")

    out.append("Signals only. Judge each line in context; a clean sentence stays.")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Check prose for AI tells, clickbait cadence, and sentence-length uniformity."
    )
    parser.add_argument(
        "path",
        nargs="?",
        help="File to inspect (omit or pass '-' to read from stdin).",
    )
    args = parser.parse_args(argv)

    if not args.path or args.path == "-":
        text = sys.stdin.read()
        label = "<stdin>"
    else:
        p = pathlib.Path(args.path)
        if not p.is_file():
            print(f"Error: file not found: {p}", file=sys.stderr)
            return 2
        text = p.read_text(encoding="utf-8")
        label = str(p)

    print(analyze(text, label))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
