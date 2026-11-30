#!/usr/bin/env python3
"""Check a declared image-edit batch map; never certify image quality or approval."""
import argparse
import json
from pathlib import Path
from typing import Any

ROLES = {"base", "identity", "title", "pose", "palette"}


def validate(data: Any, base: Path, check_files: bool = False) -> dict[str, Any]:
    """Return errors and pending evidence without modifying files or invoking media tools."""
    errors: list[str] = []
    pending: list[str] = []
    if not isinstance(data, dict):
        return {"structure": "FAIL", "errors": ["Contract must be an object"], "pending": []}
    phase = data.get("phase", "preflight")
    if not isinstance(phase, str) or phase not in {"preflight", "delivery"}:
        errors.append("phase must be preflight or delivery")
    registries: dict[str, dict[str, dict[str, Any]]] = {}
    for key in ("sources", "requests", "outputs"):
        rows = data.get(key, [])
        registry: dict[str, dict[str, Any]] = {}
        if not isinstance(rows, list):
            errors.append(key + " must be a list")
            rows = []
        for row in rows:
            if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"].strip():
                errors.append(key + ": each item needs a nonempty string id")
                continue
            if row["id"] in registry:
                errors.append(key + ": duplicate id " + row["id"])
            registry[row["id"]] = row
        registries[key] = registry
    sources, requests, outputs = (registries[k] for k in ("sources", "requests", "outputs"))
    if not requests:
        errors.append("No requested final items mapped")
    source_roles: dict[str, list[str]] = {}
    for sid, source in sources.items():
        roles = source.get("roles")
        if not isinstance(roles, list) or not roles or any(role not in ROLES for role in roles if isinstance(role, str)) or any(not isinstance(role, str) for role in roles):
            errors.append(sid + ": roles must explicitly select base/identity/title/pose/palette")
        source_roles[sid] = [role for role in roles if isinstance(role, str) and role in ROLES] if isinstance(roles, list) else []
        if source.get("inspected") is not True:
            pending.append(sid + ": original media not inspected")
    for rid, request in requests.items():
        sid = request.get("base_source_id")
        if not isinstance(sid, str) or sid not in sources or "base" not in source_roles[sid]:
            errors.append(rid + ": unresolved base source")
        references = request.get("references", [])
        if not isinstance(references, list):
            errors.append(rid + ": references must be a list")
            references = []
        for ref in references:
            if not isinstance(ref, dict):
                errors.append(rid + ": invalid reference binding")
                continue
            source_id, role = ref.get("source_id"), ref.get("role")
            if not isinstance(source_id, str) or source_id not in sources or not isinstance(role, str) or role not in ROLES or role not in source_roles[source_id]:
                errors.append(rid + ": unresolved or role-changing reference binding")
        bound = [out for out in outputs.values() if out.get("request_id") == rid]
        if len(bound) > 1:
            errors.append(rid + ": more than one final mapped to one requested item")
        if not bound:
            pending.append(rid + ": requested final not produced")
    resolved_outputs: dict[Path, str] = {}
    for oid, output in outputs.items():
        rid = output.get("request_id")
        if not isinstance(rid, str) or rid not in requests:
            errors.append(oid + ": unknown requested item")
        path = output.get("path")
        if not isinstance(path, str) or not path.strip():
            errors.append(oid + ": output file path missing")
        else:
            try:
                resolved = (base / path).resolve()
                if resolved in resolved_outputs:
                    errors.append(oid + ": output file duplicates " + resolved_outputs[resolved])
                else:
                    resolved_outputs[resolved] = oid
                if check_files and not resolved.is_file():
                    errors.append(oid + ": output file missing")
            except (OSError, RuntimeError) as exc:
                errors.append(oid + ": output path cannot be resolved: " + str(exc))
        if output.get("inspected") is not True:
            pending.append(oid + ": output media comparison pending")
        if output.get("approved") is True and not output.get("approval_evidence"):
            errors.append(oid + ": user approval evidence missing")
    if phase == "delivery" and len(outputs) != len(requests):
        errors.append("Delivered output count does not match requested final items")
    return {"structure": "FAIL" if errors else "PASS", "errors": errors, "pending": pending,
            "requested_items": len(requests), "mapped_outputs": len(outputs),
            "note": "Declared map only. Inspect actual images, dimensions, likeness, anatomy and delivery separately. No reference role grants edit permission."}


def main() -> int:
    """Read one JSON contract and print its structural result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contract", type=Path)
    parser.add_argument("--check-files", action="store_true")
    args = parser.parse_args()
    try:
        result = validate(json.loads(args.contract.read_text()), args.contract.parent, args.check_files)
    except (OSError, ValueError, TypeError) as exc:
        result = {"structure": "FAIL", "errors": [str(exc)], "pending": []}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
