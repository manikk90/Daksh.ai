#!/usr/bin/env python3
"""Audit declared retrieval provenance; do not infer raw coverage or source truth."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any

KINDS = {"direct_user", "retrieved_user_summary", "assistant_report", "third_party", "proposal", "inspected_output", "query_echo"}


def audit(packet: dict[str, Any]) -> dict[str, Any]:
    """Return usable correction pointers and an explicitly partial coverage receipt."""
    if not isinstance(packet, dict):
        raise ValueError("packet must be an object")
    rows = packet.get("sources", [])
    if not isinstance(rows, list):
        raise ValueError("sources must be a list")
    seen: set[str] = set()
    corrections, excluded, output_ids = [], [], []
    summary = False
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("each source must be an object")
        identity = row.get("id")
        if not isinstance(identity, str) or not identity.strip() or identity in seen:
            raise ValueError("source IDs must be unique nonblank strings")
        seen.add(identity)
        if not isinstance(row.get("kind"), str) or row["kind"] not in KINDS:
            raise ValueError("source kind must be explicit")
        if not isinstance(row.get("locator"), str) or not row["locator"].strip():
            raise ValueError("source locator required")
        if row["kind"] == "retrieved_user_summary":
            summary = True
        # Query echoes cannot become corrections even if a retrieval labels them USER_FACT.
        if row["kind"] == "query_echo" or row.get("query_echo") is True:
            excluded.append(identity)
        elif row["kind"] in {"direct_user", "retrieved_user_summary"}:
            corrections.append(identity)
        elif row["kind"] == "inspected_output":
            output_ids.append(identity)
    return {
        "correction_source_candidates": corrections,
        "inspected_outputs": output_ids,
        "excluded_query_echoes": excluded,
        "retrieved_summaries_present": summary,
        "coverage": "bounded_partial",
        "complete_history_checkpoint_may_advance": False,
        "research_checkpoint_may_advance": False,
        "note": "Declared source categories require human/agent judgment. This audit cannot verify raw completeness, approval, persistence or media quality.",
    }


def main() -> None:
    """Read a local evidence packet and print its bounded provenance audit."""
    parser = argparse.ArgumentParser()
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    print(json.dumps(audit(json.loads(args.packet.read_text())), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
