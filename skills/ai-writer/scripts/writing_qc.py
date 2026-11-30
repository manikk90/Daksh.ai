#!/usr/bin/env python3
"""Heuristic writing quality linter for repetition and common slop patterns.

This is not an AI detector and does not judge literary quality. It flags text patterns
that deserve editorial review.
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

PHRASES = [
    "in today's fast-paced world",
    "it is important to note",
    "when it comes to",
    "let's dive in",
    "let's unpack",
    "here's the thing",
    "the truth is",
    "at the end of the day",
    "game-changing",
    "paradigm shift",
    "revolutionary",
    "transformative",
    "thrilled to announce",
    "excited to share",
    "unlock the power",
]


def sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?।॥])\s+|\n+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def normalize(s: str) -> str:
    """Keep Unicode letters, marks and numbers without rewriting the source."""
    return " ".join("".join(
        c for c in unicodedata.normalize("NFC", s.casefold())
        if c.isspace() or unicodedata.category(c)[0] in "LNM"
    ).split())


def repeated_sentence_starts(items: list[str]) -> list[dict[str, Any]]:
    starts: list[str] = []
    for s in items:
        words = normalize(s).split()
        if len(words) >= 3:
            starts.append(" ".join(words[:3]))
    counts = Counter(starts)
    return [{"start": k, "count": v} for k, v in counts.items() if v >= 3]


def exact_repetition(items: list[str]) -> list[dict[str, Any]]:
    counts = Counter(normalize(s) for s in items if len(normalize(s)) >= 20)
    return [{"sentence": k, "count": v} for k, v in counts.items() if v >= 2]


def paragraph_issues(text: str) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    for i, p in enumerate(paras, 1):
        wc = len(normalize(p).split())
        if wc > 180:
            out.append({"paragraph": i, "words": wc, "issue": "very_long_paragraph"})
    return out


def lint(text: str) -> dict[str, Any]:
    lower = text.lower()
    phrase_hits = [p for p in PHRASES if p in lower]
    ss = sentences(text)
    words = normalize(text).split()
    return {
        "word_count": len(words),
        "sentence_count": len(ss),
        "flagged_phrases": phrase_hits,
        "repeated_sentence_starts": repeated_sentence_starts(ss),
        "exact_repeated_sentences": exact_repetition(ss),
        "paragraph_flags": paragraph_issues(text),
        "note": "Heuristic editorial flags only; not an AI detector or quality score.",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()
    text = args.file.read_text(encoding="utf-8")
    result = lint(text)
    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for key, value in result.items():
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
