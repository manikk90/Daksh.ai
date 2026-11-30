# Image-edit batch map

Use this internal preflight for ambiguous batches, multiple requested final images or mixed reference roles. Reuse available selections; do not ask the user to restate a resolved map. One request record is one requested final item. Several requests may intentionally share one base image, so output count never establishes source count.

Record `sources` with stable `id`, explicit `roles` selected from `base`, `identity`, `title`, `pose`, `palette`, and actual `inspected` status. Record `requests` with stable `id`, `base_source_id` and optional `references` containing `source_id` and one permitted `role`. Add `outputs` only after production, with `id`, `request_id`, actual `path` and actual `inspected` status. An output approved by the user additionally needs `approved: true` and `approval_evidence`. These declarations do not themselves prove inspection or approval.

```json
{"phase":"preflight","sources":[{"id":"selected-poster","roles":["base"],"inspected":false},{"id":"title-ref","roles":["title"],"inspected":false}],"requests":[{"id":"poster-final","base_source_id":"selected-poster","references":[{"source_id":"title-ref","role":"title"}]}],"outputs":[]}
```

Run `python scripts/validate_media_contract.py CONTRACT.json [--check-files]`. Use `phase: delivery` only when checking final mapping/count. Every final must have a distinct resolved file path; relative/absolute aliases or symlinks to one file do not establish separate delivered images. Missing media inspection remains explicitly pending, even if structure passes. The optional file check verifies existence, not pixels, dimensions, identity, anatomy or delivery. Never put an unavailable image into a generator as if it were inspected. Do not add unrequested edits to make a map validate.

Source/date/scope: existing supplied 5–7 November 2026 user photo/phone-hand/poster/emoji excerpts and dated saved lessons; capability implementation reviewed 8 November. This operationalizes existing user constraints, without a new creative default. Example: two final photos may share one selected original with different approved poses. Boundary: a title-only source cannot supply facial identity, and a 9:16 poster does not change the series ratio. Scope stays with the actual selected assets. Validation: local declared-map boundary cases and current Skill Creator structural validation; no media quality or speed gain established. Save receipts belong to the integrating run.
