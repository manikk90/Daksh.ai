# Waza evaluation harness (opt-in)

Daksh Brain remains the controller; Brain Evals owns evaluation design and independent QC checks results. Waza is an optional external harness for versioned agent/workflow tests, not a replacement for the existing deterministic Brain Evals and architecture checks.

## Install and verify

From the repository root:

    bash tools/install_waza.sh
    bash tools/waza_smoke.sh

The installer uses Microsoft Waza release v0.42.9 with platform-specific SHA-256 verification; the binary is local and excluded from Git. Requires curl, bash, Python 3 for the smoke script, and sha256sum or shasum. No credentials are needed for these commands. Smoke tests run in a temporary directory with the mock executor, telemetry and update checks disabled. A positive wiring assertion must pass and an impossible predicate must fail. This tests the harness, not Daksh's responses.

## Next-stage workflow evaluation

1. Pin the project revision, authorization, input fixture, expected outcome and failure predicates. Use synthetic or rights-cleared inputs, no personal data.
2. Prefer deterministic checks for exact output, scope, approval revision, deliverable identity and reproducibility. Include a wrong-revision negative control and a case with missing evidence.
3. Use the mock only for wiring. For a real agent comparison explicitly bind a supported runtime/model with approved credentials, execution scope and budget; use identical fixtures and independent grading. Default to no external write, payment, publication, generation or outreach.
4. Inspect per-case evidence and failures; keep mock, actual tool, and human creative QC evidence separate. Do not promote learning or edit live brain state automatically.
5. Keep existing CI gates active. This setup does not schedule new jobs or start live benchmarks.

Official sources: [pinned release](https://github.com/microsoft/waza/releases/tag/v0.42.9) and [quick start](https://github.com/microsoft/waza/blob/main/site/src/content/docs/quick-start.mdx).
