# Brain Evals | Full source edition 2026-11-30

Export date: 2026-11-30. Status: **repository_implementation**. Source revision: `c77fe041bba5a72baa345528d307ddef148f79e3`.

Canonical procedure: [SKILL.md](../skills/brain-evals/SKILL.md). The full authored Markdown modules, current structured learning records and complete resource index follow. Scripts, tests and supporting assets are in the matching skill folder in the full ZIP.

## Authority and current scope

The human user has final authority; Daksh Brain coordinates specialists. Apply the latest explicit same-scope instruction and source correction before older examples or dated maintenance notes. A source file is not a running worker, verified timer, account connection or media-quality result. Private live bindings have been removed from this portable copy; resolve them through the authorized current account when executing.

## Complete resource index

| File | SHA-256 |
| --- | --- |
| [SKILL.md](../skills/brain-evals/SKILL.md) | `39777d8f01f449ebd65e780190974a8e407b61e457e6e02c1b47ed7cbc1f1ea6` |
| [agents/openai.yaml](../skills/brain-evals/agents/openai.yaml) | `5cbaf08e944d191548b02e58dec6205a87f2ae1b293f736637587a6b07d64fc6` |
| [cases/director.json](../skills/brain-evals/cases/director.json) | `db0792b0f2f66ac67ab70954e2613ac8d74d410d05ee505ca04424fb0e8e5b80` |
| [cases/routing.json](../skills/brain-evals/cases/routing.json) | `d22da0eb4688afa0a2c1fc8b35d0d8375f9050ab940e974666d6f083fd173827` |
| [cases/socials_music_dubbing.json](../skills/brain-evals/cases/socials_music_dubbing.json) | `b6e3e3ece73eeb7956579d42197cf1573cb8b204d14409bde567e6488bd68ca6` |
| [references/writing-cases.md](../skills/brain-evals/references/writing-cases.md) | `2cf23c1ee66421ac425c86eac0c11fec70d5839a38b253796ee803e1e00040ed` |
| [scripts/graders.py](../skills/brain-evals/scripts/graders.py) | `513153ff060a4924122d9c25429404f7723f828c4e308ce73c89acbf28954d01` |
| [scripts/run_evals.py](../skills/brain-evals/scripts/run_evals.py) | `1402bd5378448249aef01cb62b7d8e9d09919a2c0e9f3ac15c63a4d23cf219c8` |
| [scripts/test_graders.py](../skills/brain-evals/scripts/test_graders.py) | `8db8f72cc830386795086ca4279e08d507b8c1ec8fbc59fc2c6c538cefc20f6d` |

<!-- source-module: skills/brain-evals/SKILL.md -->
## Source module: SKILL.md

---
name: brain-evals
description: "Test whether maniik's agents and skills actually follow Manik's locks and route correctly: run deterministic lock-compliance evals (DIALOGUE last, exact tags, no Refs line, Naina eyelids, word-locked dubbing, shared IG/FB caption, Suno 800 chars), routing evals, and with-skill vs baseline model runs that measure each skill's lift. Use for brain evals, test my agents, kya skill kaam kar rahi hai, regression check, eval gate before merging a skill or lesson change, and turning a new user correction into a test case."
---

# Brain evals

This is the eval gate for the maniik brain. A skill edit, a new lesson or a `gm build` capability is only "done" when its evals pass. Respond in direct Roman Hinglish.

## Commands
```bash
# 1. Graders correct? Every case's pass/fail fixtures (no model, run in CI)
python skills/brain-evals/scripts/run_evals.py selftest
# 2. Do skill descriptions route correctly? (no model, run in CI)
python skills/brain-evals/scripts/run_evals.py routing
# 3. Grade one saved agent output
python skills/brain-evals/scripts/run_evals.py grade dir-dialogue-last output.txt
# 4. Real behavior: with-skill vs baseline, N trials (costs model usage)
python skills/brain-evals/scripts/run_evals.py run --skill ai-native-director --trials 3 \
    --agent-cmd "claude -p" --out research/evals/YYYY-MM-DD-<skill>.json
```

## Gate rules
- **Regression cases** (`kind: regression`) encode explicit, approved user locks. Any change to the owning skill must keep its with-skill pass rate at ≥ 90%. A drop blocks the change.
- **Lift:** if the with-skill rate is not clearly above the baseline (no skill) over at least 3 trials, the skill text isn't doing work for that case. Shorten or rewrite it before adding more rules.
- **Routing cases** must stay at 100%. If a new skill steals routes, tighten its description.
- Model runs are non-deterministic. Never judge from a single trial, and report pass rates, not anecdotes.

## Add a case from a new correction
Read [writing cases](../skills/brain-evals/references/writing-cases.md). In short:
1. Quote the lock's source file.
2. Write a self-contained task that would tempt the old mistake.
3. Choose the smallest deterministic checks.
4. Add one pass fixture and one fail fixture.
5. Run `selftest`.

Each `gm build` capability ships with at least 3 cases.

## Boundaries
These graders check format and lock compliance. They don't judge creative quality, likeness, acting, audio or lip sync, so don't claim those from an eval pass. Only Manik's explicit locks become regression cases. Assistant suggestions don't. Cases must not contain secrets. They may contain project tags because the repo is private.
<!-- end-source-module: skills/brain-evals/SKILL.md -->

<!-- source-module: skills/brain-evals/references/writing-cases.md -->
## Source module: references/writing-cases.md

# Writing eval cases

A case lives in `skills/brain-evals/cases/*.json` (a JSON list). Fields:

| Field | Meaning |
|---|---|
| `id` | Unique, `<skill-prefix>-<rule>` (e.g. `dir-no-refs-line`) |
| `skill` | The owning skill ID under `skills/` |
| `kind` | `regression` (approved lock, must hold) · `capability` (new ability being hill-climbed) · `routing` (a prompt must route to the skill) |
| `lock` | The source file and rule the case encodes. Never write a case without a source. |
| `task` | A self-contained prompt for the agent. Include every tag and exact line the agent needs. |
| `checks` | A list of deterministic checks (types below) |
| `fixtures.pass` / `fixtures.fail` | At least one known-good and one known-bad output. `selftest` proves the checks separate them. |
| `strip_fences` | Default true: markdown ``` lines are ignored before grading |

## Check types
| Type | Params | Use for |
|---|---|---|
| `regex_present` / `regex_absent` | `pattern`, `flags` (`i`, `s`) | Required or forbidden wording, e.g. no `Refs (continuity)` |
| `count_regex` | `pattern`, `min`, `max` | Exactly one `DIALOGUE:` line |
| `last_line` | `pattern` | DIALOGUE as absolute last content |
| `blank_line_before` | `pattern` | Blank line before DIALOGUE |
| `tags` | `required`, `allowed`, `forbidden` | Exact `@tags`, frame-local inventory |
| `max_chars` | `max` | The Suno 800-character cap and other length budgets |
| `preserves_words` | `text` | Word-locked dialogue. Ignores `[tags]`, punctuation and case; order must match |
| `scan_top` | `expect`, `within` | Routing: the skill appears in gm_scan's top N for the task |

## Good case checklist
- The task tempts the known failure (e.g. a tight shot in a crowd scene, to test the `@crowd` rule).
- Its checks test only the lock, so a valid creative choice can't fail it.
- The fail fixture is a realistic mistake, not gibberish.
- When a lock is scoped (one project or shot), the task states that scope.
- **Graduation:** a `capability` case that passes ≥ 90% across two runs becomes `regression`.
- When Manik supersedes a lock, update or retire its case in the same change. Don't leave contradictory cases.
<!-- end-source-module: skills/brain-evals/references/writing-cases.md -->
