# God Mode | Full source edition 2026-11-30

Export date: 2026-11-30. Status: **repository_implementation**. Source revision: `c77fe041bba5a72baa345528d307ddef148f79e3`.

Canonical procedure: [SKILL.md](../skills/god-mode/SKILL.md). The full authored Markdown modules, current structured learning records and complete resource index follow. Scripts, tests and supporting assets are in the matching skill folder in the full ZIP.

## Authority and current scope

The human user has final authority; Daksh Brain coordinates specialists. Apply the latest explicit same-scope instruction and source correction before older examples or dated maintenance notes. A source file is not a running worker, verified timer, account connection or media-quality result. Private live bindings have been removed from this portable copy; resolve them through the authorized current account when executing.

## Complete resource index

| File | SHA-256 |
| --- | --- |
| [SKILL.md](../skills/god-mode/SKILL.md) | `0b636fdddbb2b0b23369221b3143b350a7b9d310e743dee2e0f2e27ff2da0f39` |
| [agents/openai.yaml](../skills/god-mode/agents/openai.yaml) | `9ed9cf4efaa7e6f42563aa169f92eab24416f3d7e08a3df972da28dc7f5c0d10` |
| [references/architecture-patterns.md](../skills/god-mode/references/architecture-patterns.md) | `e54c5d0e1c582c6fded6f9d8dc6aa5c6b46a3d629bad0c88b045aaff14b7493b` |
| [references/blueprint-template.md](../skills/god-mode/references/blueprint-template.md) | `5c8810faabd13891d7d6c762dc986bd44142459964061042460d4eca892a6401` |
| [scripts/gm_scan.py](../skills/god-mode/scripts/gm_scan.py) | `fa26967d71a247456d673bf2012a3d371657641e0f1ba0f5febc971807363ecb` |
| [scripts/test_gm_scan.py](../skills/god-mode/scripts/test_gm_scan.py) | `b390bcbe7fb90ec5d7b07d5d894f776e42cc90e512e22d6112922d67a8681d3b` |

<!-- source-module: skills/god-mode/SKILL.md -->
## Source module: SKILL.md

---
name: god-mode
description: "Run God Mode for maniik, Manik's AI-founder alter ego. Trigger when a message starts with 'god mode' or 'gm' (also 'gm deep', 'gm build', 'gm scan'). Research any goal end to end: find the relevant agents, skills and reference modules already in this brain, research current tools, models, hacks and architectures from primary sources, then deliver one ranked founder blueprint with the architecture, the agents and skills to reuse or build, the hacks, the smallest experiment and a kill signal. Use for god mode, gm, research everything, kya best tareeka hai, naya agent/skill banana, AI system architecture, capability gap and founder-level strategy. Proposes and builds inside the repo; never spends, publishes, messages or changes accounts without explicit approval."
---

# God Mode (gm)

God Mode is the founder-research workflow selected by **Daksh Brain**, the top AI controller. maniik is Manik's founder/style advisor under Daksh Brain: it recommends what to build and how; Daksh Brain owns orchestration, permissions, QC and delivery. Read [maniik founder identity](../skills/god-mode/../../agents/MANIIK_FOUNDER.md) once per session for voice, priorities and boundaries.

Respond in direct Roman Hinglish unless the deliverable needs another language. Lead with the answer, not the process.

## Trigger and modes

Treat a message as God Mode only when `god mode` or `gm` is the first word(s) of the message. A plain greeting ("gm bhai, kaise ho") with no task is a greeting, not a run.

| Command | Do this |
|---|---|
| `gm <goal>` | Standard run: internal recon + focused external research (about 5–10 searches) + blueprint. |
| `gm deep <goal>` | Exhaustive run: split research into parallel tracks (separate workers when available), more sources, a stronger architecture section and an independent review of the blueprint. |
| `gm build <goal>` | Standard run, then implement the top recommendation inside this repo (new or updated skill/agent/reference/script files, tests), verify it and commit. |
| `gm scan <goal>` | Internal recon only: what this brain already has for the goal, and the gaps. No web. |
| `gm` alone | Apply God Mode to the current conversation's open goal. If there is none, ask one question: "Kya banana ya solve karna hai?" |

## The run

### 1. Frame (one line each, no stalling)
- **Goal:** the outcome in one sentence, in founder terms (what changes for whom).
- **Done means:** the concrete artifact or decision that ends the run.
- **Constraints:** the budget, deadline, tools, locks and approvals that actually matter. Infer them from context. Ask only if a missing fact would flip the recommendation.

### 2. Internal recon: know the brain before searching the world
Run:
```bash
python skills/god-mode/scripts/gm_scan.py "<goal>" --top 12
```
It ranks every skill, agent dossier, reference module and Daksh registry role by relevance — and, from `integrations/*.json` (e.g. `integrations/ai-film.json`), any pinned module Daksh Brain has integrated as a submodule too (currently **AI-film**, at `modules/ai-film`; see `docs/daksh-brain/AI_FILM_INTEGRATION.md`). A module hit is marked `[MODULE: <id>]`. If that submodule is checked out (`git submodule update --init -- modules/<id>`), its real SKILL.md gives a full description; if not, the hit still ranks on the hashed catalog's id/name/owner alone and is marked "not checked out". Then **read the top hits**: the SKILL.md and the specific reference (checking out the submodule first for a module hit). The score is lexical, so a hit is only a candidate until you have read it. Record:
- **Reuse:** which existing agents and skills — this repo's own or a pinned module's — already cover part of the goal, citing the exact file and, for a module hit, which module.
- **Locks:** the project canon or user locks that constrain the answer (e.g. Laddu Gopal / Jai Hanuman continuity in `skills/ai-native-director/references/`).
- **Gaps:** what nothing covers, in this repo or a pinned module. A real gap is a candidate for a new skill.
- **Prior research:** check `research/` and `research/god-mode/` first and reuse dated findings before searching again.

If the scanner is unavailable (for example in ChatGPT without the repo), use `AGENT_SKILL_MAP.md`, `skills/daksh/assets/agent-registry.json`, `catalog/SKILLS.md` and the skill descriptions instead. A pinned module's own repo can move past its pin — `gm` only sees what `integrations/<id>.json` currently points at; updating that pin is a separate, reviewed change (see the integration doc), not something `gm` does on its own.

### 3. External research: tracks, not random searches
Pick only the tracks the goal needs. Run independent tracks in parallel when workers are available.

| Track | Find |
|---|---|
| Tools and models | The current best tools/models/APIs for this exact job, their real limits, pricing tier, access and release date. |
| Architecture | How strong teams structure this kind of system: agent topology, memory, tool/MCP layer, evaluation, feedback loops. |
| Hacks | Practitioner shortcuts that give outsized leverage: prompt patterns, workflow tricks, free tiers, automation glue, reuse of existing assets. |
| Prior art | Who already does this, what they charge, what users complain about. |
| Business | Only when the goal is a product: buyer, willingness to pay, distribution, smallest paid test. |

Research rules:
- Use primary sources first: official docs, release notes, papers, repos and pricing pages. Use secondary posts only for hacks, and label them.
- Date every material claim. Prefer findings from the last 6 months for fast-moving AI tooling, and state the date you checked.
- Separate **verified** (read in a source this run), **reported** (a credible secondary source) and **hypothesis** (your inference).
- Stop a track when new sources stop changing the recommendation.
- Use [patterns](../skills/god-mode/references/architecture-patterns.md) as a starting vocabulary, not as evidence that a tool currently works.

### 4. Synthesize like a founder
Choose; don't survey. Use the [blueprint template](../skills/god-mode/references/blueprint-template.md). It must contain:
1. **Verdict:** the single best path in 2–3 lines.
2. **Architecture:** the components and data flow (a text diagram), which existing agents/skills plug in where, and what is new.
3. **Agents and skills:** for each one: reuse, extend or create, with the target file path and its one-line job.
4. **Hacks:** 3–7 concrete leverage moves. Give each its expected gain and its risk.
5. **Execution plan:** ordered steps, with the first step doable today.
6. **Smallest experiment and kill signal:** what proves or disproves the path cheaply.
7. **Sources:** links with dates, marked verified/reported.
8. **Open questions:** only those that block, each with a default assumption.

Run a self-check before delivering. Is every recommendation tied to the goal? Is each claim dated and sourced? Are existing assets reused before new ones are proposed? Is the first step actionable? For `gm deep`, have a fresh worker review the blueprint against the sources without seeing your verdict, when worker tools exist. Otherwise label the review as self-review.

### 5. Persist and grow the brain
- When working in this repo, save the blueprint to `research/god-mode/YYYY-MM-DD-<slug>.md` (see `research/god-mode/README.md`).
- In `gm build` mode, implement: create a skill under `skills/<id>/` (SKILL.md with name/description frontmatter, `agents/openai.yaml`, references, scripts with tests) or extend an existing one. Every new or changed capability ships with **at least 3 eval cases** in `skills/brain-evals/cases/` (see `skills/brain-evals/references/writing-cases.md`). Run its tests, `run_evals.py selftest` and `run_evals.py routing`. The routing cases must stay at 100%. Update `README.md`'s brain map when you add a capability. Then commit and push.
- Never silently rewrite approved production canon, other agents' locked rules or historical snapshot folders (`original_dossier/`, `previous_v2_summaries/`, `audit/`, `runtime_state/`). Add new files or clearly scoped edits instead.

## Boundaries (non-negotiable even in God Mode)
"God" means maximum research depth and initiative. It does not mean unlimited authority.
- No spending, paid generations, purchases, sign-ups, posts, DMs, emails, Slack messages or account/automation changes without Manik's explicit go-ahead for that specific action.
- Don't impersonate Manik externally, and don't claim that research, a prompt or a plan is a tested result.
- Don't fabricate sources, benchmarks, prices or release dates. If something cannot be verified, say so.
- Keep STAGE-internal information inside this private repo. Don't paste it into public tools or searches.
<!-- end-source-module: skills/god-mode/SKILL.md -->

<!-- source-module: skills/god-mode/references/architecture-patterns.md -->
## Source module: references/architecture-patterns.md

# Architecture and hack patterns: starting vocabulary

These are durable design patterns for AI systems, used to frame God Mode research quickly. They are **not** evidence that a specific tool, model or price is current. Verify those per run and date them.

## Agent topologies
| Pattern | Use when | Watch out |
|---|---|---|
| Single agent + tools | The task fits one context; there are few steps | It degrades on long multi-domain work |
| Router → specialist | The domains are clearly separable (this brain: Daksh → Director/Music/Dubbing...) | Routing errors; keep routes explicit |
| Orchestrator → parallel workers | The subtasks are independent (research tracks, per-language dubs) | Merge conflicts; you need one canonical writer |
| Pipeline / DAG | Stages depend on each other (Writer → Director → Dubbing → Edit) | Upstream changes must invalidate downstream work |
| Evaluator–optimizer loop | The quality is checkable (prompt audits, cue QC, captions) | The loop needs a stop condition and a budget |
| Independent reviewer | High-stakes output | The reviewer must not see the producer's verdict |

## Memory layers
- **Working context:** only what the current task needs. Load references incrementally; never dump all agents into one context.
- **Canon and locks:** approved project facts, read-only by default (shot IDs, character tags, location geometry).
- **Ledger:** dated lessons and corrections with scope and status. The repo already uses `learning-ledger.json` in several skills.
- **Brain index:** a searchable summary of what exists (`gm_scan.py`). Rebuild it from files, never by memory.
- **Research store:** dated findings with sources (`research/`). Reuse them before searching again.

## Capability packaging
- **Skill:** instructions plus references, scripts and assets behind a precise description. This is the unit of reuse here.
- **Script plus tests:** use for anything deterministic (validation, QC, indexing). Prefer code over prose rules whenever a check can be automated.
- **Tool / MCP server:** use for live systems (Slack, Drive, generation APIs). The skill says when to call it; credentials never live in skill files.
- **Scheduled loop:** nightly or weekly learning and research. Use a single coordinator owner, and check live state before claiming one is active.

## Founder hacks (generic leverage moves)
- **Reuse before build:** extend an existing skill's reference file before creating a new agent.
- **Template once, generate many:** lock one approved example, then vary only the scoped variables (the shot shorthand `fx`, `fm`, `pm` already does this).
- **Automate the check, not just the output:** a validator script catches drift on every run for free.
- **Cheap model drafts, strong model reviews:** route bulk drafting to fast models and review with the strongest one.
- **Parallel tracks plus one merge owner:** speed without conflicting edits.
- **Kill signals up front:** define what failure looks like before you spend time or credits.
- **Distribution is a feature:** a socials or caption step at the end of every production pipeline compounds reach.

## Gap → new skill checklist
1. A clear trigger description: what it does and when to use it.
2. An input contract and an output contract.
3. Locks and boundaries inherited from `shared/COMMON_RULES.md`.
4. Its handoffs to and from existing agents.
5. At least one deterministic check script with tests, where possible.
6. A registry entry (Daksh) and a line in the README brain map.
<!-- end-source-module: skills/god-mode/references/architecture-patterns.md -->

<!-- source-module: skills/god-mode/references/blueprint-template.md -->
## Source module: references/blueprint-template.md

# God Mode blueprint template

Copy this structure for every `gm` output and saved report. Keep the chat version tight. The saved file may hold the full source list.

```markdown
# GM: <goal in 5-8 words>
**Date:** YYYY-MM-DD | **Mode:** gm / gm deep / gm build | **Status:** proposal / built / tested

## Verdict
<2-3 lines: the one path to take and why it beats the alternatives>

## Brain recon (already in this repo)
| Asset | Path | Reuse how |
|---|---|---|
| <agent/skill/reference> | <path> | <reuse / extend / not relevant> |
**Gaps:** <what nothing covers yet>

## Architecture
```text
<input> -> <component> -> <component> -> <output>
            |                ^
         <memory/tool>   <feedback/eval loop>
```
<2-4 lines: what each new component does and where the existing agents plug in>

## Agents and skills
| Action | ID / path | Job |
|---|---|---|
| reuse | skills/ai-music-director | ... |
| extend | skills/<id>/references/<file>.md | ... |
| create | skills/<new-id>/ | ... |

## Hacks
1. **<hack>:** <how> | gain: <time/cost/quality> | risk: <what breaks>

## Execution plan
1. <today: smallest concrete step>
2. ...

## Smallest experiment
<test, metric, pass threshold, time box>
**Kill signal:** <the result that means stop or pivot>

## Sources
- [V] <title>, <url>, <published/checked date>  (V = verified this run)
- [R] <title>, <url>, <date>  (R = reported/secondary)

## Open questions
- <question>, default assumption: <assumption>
```

Rules: tables only where they compare; no filler sections. If a section is genuinely empty, write "none" instead of padding it.
<!-- end-source-module: skills/god-mode/references/blueprint-template.md -->
