# Filmmaking Grammar | Full source edition 2026-11-30

Export date: 2026-11-30. Status: **current_authored_source**. Source revision: `d0a91ec0b133ffe8a80b1c43ee92232515d9c103`.

Canonical procedure: [SKILL.md](../skills/filmmaking-grammar/SKILL.md). The full authored Markdown modules, current structured learning records and complete resource index follow. Scripts, tests and supporting assets are in the matching skill folder in the full ZIP.

## Authority and current scope

The human user has final authority; Daksh Brain coordinates specialists. Apply the latest explicit same-scope instruction and source correction before older examples or dated maintenance notes. A source file is not a running worker, verified timer, account connection or media-quality result. Private live bindings have been removed from this portable copy; resolve them through the authorized current account when executing.

## Complete resource index

| File | SHA-256 |
| --- | --- |
| [SKILL.md](../skills/filmmaking-grammar/SKILL.md) | `20ff7aabe19c2e6c7c1e066bfcc493e4c84e0f71c0fd88c607eeec4863734391` |
| [agents/openai.yaml](../skills/filmmaking-grammar/agents/openai.yaml) | `bddc7ac17cde4a7b7e7d98b6ddfbea03413f639ca20a79178a925ed327698796` |
| [assets/icon.svg](../skills/filmmaking-grammar/assets/icon.svg) | `e9301497fa98ef56aaca7ede0857b9a18dc06c34040f0679c609a6bf49b1d38b` |
| [assets/sequence-contract.template.json](../skills/filmmaking-grammar/assets/sequence-contract.template.json) | `b84ad87c3866dc695b6da913c01826bdced80485118930334ac612198a87dc54` |
| [references/animatic-finishing.md](../skills/filmmaking-grammar/references/animatic-finishing.md) | `c9df79bea3fb1617f9c9e5e6e4bd17de289b83b6d17088289e4352e5415509c1` |
| [references/continuity-coverage-editing.md](../skills/filmmaking-grammar/references/continuity-coverage-editing.md) | `be83e4b2d65c65e06905b2231d13bdf7ab6457d3407ac0a166354fc7fb67ffbd` |
| [references/drama-pov-performance.md](../skills/filmmaking-grammar/references/drama-pov-performance.md) | `d884250dea85d032af1c9f439d99dde47e6f55545eef6b2fd9acdcebaf6a7d69` |
| [references/examples-checks.md](../skills/filmmaking-grammar/references/examples-checks.md) | `65562981f72883c8f7020865ff40382124e4db8f19ce36978e184067e117063b` |
| [references/optics-light-colour.md](../skills/filmmaking-grammar/references/optics-light-colour.md) | `ec54a1cc712667fc9ddc1025500b8ed59e044fd7b554668c2024a852a4950600` |
| [references/sound-score.md](../skills/filmmaking-grammar/references/sound-score.md) | `885a066cc9d788f46c17db819db7242e76900df5f3239948ab91cc49fe210bfb` |
| [references/source-notes.md](../skills/filmmaking-grammar/references/source-notes.md) | `725ea66d14200ee6f3674290314c01aa221b733f022e396247b657c7c2bfd263` |
| [scripts/audit_sequence.py](../skills/filmmaking-grammar/scripts/audit_sequence.py) | `51b14ec0f3136ee10f199e2e350bdad424df5447552940d7ff56c349173bd740` |

<!-- source-module: skills/filmmaking-grammar/SKILL.md -->
## Source module: SKILL.md

---
name: filmmaking-grammar
description: "Plan and review film scenes using dramaturgy, POV/audience knowledge, mise-en-scene, spatial/action continuity, editorial grammar, coverage priorities, performance progression, optics, lighting/exposure, sound perspective, motifs/grandeur, timed animatics and technical finishing. Use for scene development, substantive shot/storyboard planning, continuity repairs, editability audits, sound/score spotting, previs/animatics and final delivery checks. Preserve approved source, identities, exact tags, world geometry, dialogue and existing production gates. Includes operational rules, examples, handoff fields and a declared-sequence audit helper; text checks never certify generated media."
---

# Film Grammar and Continuity

Apply film language to the actual story and requested artifact. Coordinate with the active Writer, Director, Art Direction, Location, Music and Editor workflows. Keep their existing approval gates and one authoritative project record. Do not create new screenplay, design or render approvals merely by loading this skill.

## Load only the needed layer

| Task | Read |
|---|---|
| Scene writing, POV or acting | [Drama, POV and performance](../skills/filmmaking-grammar/references/drama-pov-performance.md) |
| Shot planning, continuity or editability | [Continuity, coverage and editing](../skills/filmmaking-grammar/references/continuity-coverage-editing.md) |
| Lens, camera, lighting or colour consistency | [Optics, light and colour](../skills/filmmaking-grammar/references/optics-light-colour.md) |
| Sound perspective, dialogue or scoring | [Sound and score](../skills/filmmaking-grammar/references/sound-score.md) |
| Timed board, production priorities or delivery | [Animatic and finishing](../skills/filmmaking-grammar/references/animatic-finishing.md) |
| Concrete application and QC repair | [Examples and checks](../skills/filmmaking-grammar/references/examples-checks.md) |
| Attribution or factual boundaries | [Source notes](../skills/filmmaking-grammar/references/source-notes.md) |
| Repeated structured continuity/coverage failure | Optional [sequence template](../skills/filmmaking-grammar/assets/sequence-contract.template.json) and `scripts/audit_sequence.py` |

Reuse approved context for a micro-edit. Do not load every reference, create a JSON contract or re-run a complete production pipeline for one fully specified prompt correction. Keep deeper reasoning internal when only final prompts are requested.

## Run the scene-to-edit workflow

1. **Resolve source and freedom.** Identify requested artifact and scene boundary, approved source/version, current overrides, exact asset bindings and meaningful unknowns. Separate source fact, owner approval, proposal and inspected result. For a locked screenplay, diagnose drama without rewriting approved words or adding plot.
2. **Resolve dramatic information.** Establish character objective, obstacle, tactic/subtext, stakes, starting/ending state, intended audience knowledge and reveal order. Permit quiet sustained scenes without forcing a twist or conflict. Record who can see/hear/feel each stimulus.
3. **Lock a usable world.** Preserve approved master geometry, relative cast/prop positions, entrances, facing, scale, anatomical ownership, contact and source lighting. Translate these into each camera view; never mirror a person or move a set to satisfy screen composition. Keep crop-hidden state internally.
4. **Design performance and attention.** Give the action a purpose; allow listening and processing before a response. Carry emotional state across cuts. Select camera, focus, mise-en-scene and sound to express the beat; do not choose a decorative angle then invent action to justify it.
5. **Plan editable coverage.** Map required beats to indispensable shots; add useful bridges/reactions/inserts and optional beauty coverage separately. Specify selected still instants versus video start/end states. Choose cuts from information, emotion, action phase and eye trace. A 3x3 sheet has nine cells; it does not automatically contain nine unique beats or a whole scene.
6. **Resolve time and sound.** Distinguish edited duration from take/generation length and handles. Separate estimated timing from measured dialogue/action. Define diegetic/source sound, subjective hearing, ambience, score and silence; preserve exact words and reveal timing. Use a timed animatic when needed; an untimed image grid is not one.
7. **Compile and inspect.** Compile each shot using only its visible/relevant inventory and operationally necessary instructions. Keep global state, reasoning and full scene registers outside executable cells. Inspect actual images, clips and assigned audio before declaring their domains passed. Check picture-to-picture continuity as well as each isolated frame.

## Preserve the output contract

- Keep exact supplied shot IDs, approved character/costume/prop/location-view tags, dialogue and requested duration unless authorised to change them. Never invent a missing view suffix or asset binding.
- Use approved face references for identity only unless another transfer is requested. Do not beautify, redesign or silently change costume/hair/scale.
- For screenshot-to-video/fm retain the actual first-frame role, composition, blocking, focus and light; allow only compatible motion. For fc preserve lighting unless relighting is requested and remove non-scene UI/overlays. A conceptual lighting preference does not override a source frame.
- Keep offscreen audio in its audio role; it does not add a visible speaker. Retain correct owners for a visible hand, shoulder, silhouette or reflection. Do not add invisible bags, full costumes or unrelated cast to inserts.
- Put all directions before the final separated DIALOGUE paragraph, with nothing after it, for dialogue video prompts. Do not render dialogue/captions in storyboard stills unless requested. Keep prompt-only outputs compact and copy-ready; use one box when requested and omit global lock preambles.
- For grandeur preserve the approved temple/set master and world anchors. Use scale cues, deep staging, processional movement, reveal rhythm and sound instead of unapproved new architecture, smoke, props, crowds or supernatural effects.

## Use a proportionate shared handoff

For substantive work, extend the existing scene record with needed fields rather than building a second canon:

`source/version | scene boundary | objective/subtext | audience knowledge/reveal | perception permissions | required beats | world/prop states | shot purpose/priority | camera/local bindings | selected instant or entry/action/exit | cut pair | duration/basis/handles | sound/score role | artifact/version | review domains/evidence | pending work`

Writer owns story intention and locked words; Location owns connected masters/geometry; Art Direction owns authorised visual systems; Director owns staging/coverage; Music/Sound owns the relevant acoustic/musical plan; Editor owns assembled timing/conform. One assistant may perform these roles sequentially. Do not imply separate workers ran unless they did.

## Audit and claim only what is checked

Check source fidelity, dramatic/perception logic, frame-local bindings, world/action/contact continuity, performance progression, editorial coverage, optics/light/material coherence, sound perspective, timing and delivery. Keep planning, actual visual, temporal, audio and approval statuses separate. Review a declared state against actual visible evidence, not against the prompt alone.

For structured repeated failures run `python scripts/audit_sequence.py /absolute/path/contract.json`. It checks supplied beat coverage, states, transitions, perceptions, durations and annotated observations. It does not infer visibility, recognise faces, measure audio, inspect video or certify filmmaking quality. Keep existing project/runtime and handoff validators authoritative for their own schemas; this optional contract does not replace them.

Preserve unknown/out-of-crop states as unobserved. Record stale evidence when source/artifact versions change. A known mismatch is a failure; an uninspected domain remains pending. Apply the smallest authorised repair and recheck its affected dependencies. Do not claim model training, automatic cross-chat access, always-running agents, new schedules or measured quality gains from saved instructions.
<!-- end-source-module: skills/filmmaking-grammar/SKILL.md -->

<!-- source-module: skills/filmmaking-grammar/references/animatic-finishing.md -->
## Source module: references/animatic-finishing.md

# Animatic, production priorities and finishing

## Index
- Time the story before costly execution
- Plan useful production coverage
- Finish the actual media
- Completion and scope

## Time the story before costly execution

- **Storyboard:** selected visual instants/coverage; a static grid has no verified runtime.
- **Animatic:** storyboard images arranged on a timeline with meaningful durations and, where available, dialogue/scratch audio.
- **Previs:** advance visual exploration of staging/camera/sequence; its fidelity and timing vary.
- **Techvis:** technical planning of how intended shots can be executed with real geometry, equipment/tool capabilities and constraints.

For a substantial timed scene, choose a real timebase and target duration, load supplied/approved audio, assign start/end times to selected frames, and distinguish holds, actions, processing pauses, transitions and overlaps. Measure actual audio when bytes are available. A words-per-minute calculation is an estimate, not a recorded performance.

Compare shot allocation with the duration available. A spoken line longer than its assigned shot requires an authorised longer duration, a feasible overlap across shots, changed coverage or a source/creative decision. Never silently truncate words, accelerate delivery unnaturally or claim sync from a spreadsheet. Preserve source and picture/render approvals already required by the active workflow.

An animatic tests readability, emotional rhythm, reveals, coverage and cut connections; it is not final motion/acting. Mark scratch images/audio and missing takes. When asked only for an animatic plan, provide timings/assumptions rather than claim an MP4 exists. When actual media is requested and tools permit, build and inspect the artifact.

## Plan useful production coverage

Prioritise essential story coverage, useful bridges/reactions/inserts and optional beauty shots. Track approved assets, actual usable takes, missing pickups and dependencies. A spectacular establishing view cannot replace the only legible piece of evidence or hand transfer.

Separate edited duration, requested generated-take length and handles. Keep handles feasible at both ends; do not claim nonexistent extra footage. Group work by stable location/look/lighting where useful, while maintaining story chronology in the edit. Limit repair to affected shots; a changed facial detail need not regenerate an unrelated establishing shot.

Use current official tool limits for actual generation planning. Do not invent shot caps, frame-rate controls, simultaneous actor capacity or exact reference fidelity. Track real retry/useful-take evidence before claiming cost or speed improvements.

For a request for N storyboard sheets, plan the requested N deliverables and actual source coverage. If the source cannot fit usefully, explain the concrete scope/trade-off; do not quietly deliver fewer sheets or fill every cell with unrelated new story. Keep alternatives separate from sequential frames.

## Finish the actual media

| Term/check | Record or inspect |
|---|---|
| Conform | Final picture references the intended source/take versions and timeline |
| Timebase/frame rate | Actual media rate, timeline rate and duration/sync behaviour |
| Aspect ratio/resolution | Real dimensions/crops, including per-cell dimensions for a board |
| Colour management | Actual source interpretation, transforms and intended output tags/display |
| Audio stems | Existing separated dialogue/music/SFX/ambience as requested, with consistent sync/levels |
| EDL/XML/AAF | Applicable edit/interchange data only if created/supported; no implied software compatibility |
| Safe areas/copy | Actual deliverable/platform composition, text placement and exact approved words |
| Loudness/true peak | Measured output against the agreed delivery specification |
| Final QC | Visual, temporal, audio, continuity, technical metadata and requested scope |

Do not describe an image as native 4K from a prompt target; inspect pixel dimensions. A 4K 3x3 board does not make each cell a 4K frame. Do not relabel upscaled assets as native detail. Do not treat export success, container metadata or a QC JSON as approval of content.

Maintain source/take provenance, exact timeline destination, artifact version and review extent. A source/master change invalidates affected dependent shots and approvals according to the existing workflow; it does not authorise deleting inconvenient references.

## Completion and scope

Report the requested result and what was actually executed/inspected. Keep ungenerated/uninspected video/audio pending. A source plan, prompt, generated image, assembled animatic, final clip and owner-approved deliverable are distinct outcomes. Never claim background self-training or permanent services from instructions.
<!-- end-source-module: skills/filmmaking-grammar/references/animatic-finishing.md -->

<!-- source-module: skills/filmmaking-grammar/references/continuity-coverage-editing.md -->
## Source module: references/continuity-coverage-editing.md

# Continuity, coverage and editing

## Index
- Continuity and camera coordinates
- Script supervision records
- Coverage and priorities
- Cut grammar and eye trace
- Optional declared-sequence audit

## Continuity and camera coordinates

Preserve world-space position/facing, distance, anatomy, prop ownership, support and action state. Select a camera around that world. Do not exchange physical positions to preserve screen order through a reverse. Map the actual visible background to its exact approved view.

| Term | Use | Boundary |
|---|---|---|
| Line/axis of action | Establish the interaction/movement axis | It is not an instruction to freeze every camera |
| 180-degree system | Preserve intelligible screen relationships in coverage | An intentional crossing needs deliberate reorientation, not an accidental reversal |
| Screen direction | Track projected movement/facing through cuts | It is distinct from world compass directions and anatomical sides |
| Eyeline match | Relate look direction/height to its actual target | Blind characters require their actual sensory rules |
| Match on action | Continue the same action phase across a cut | Do not restart a completed handover |
| Raccord/action matching | Match relevant action, costume/prop and spatial details | A broad label does not replace checking actual frames |

For an upright direct front view, anatomical right normally projects to image-left; from directly behind it projects to image-right. Oblique views, head/torso turns, camera roll, reflections and mirrored media require checking actual geometry rather than applying that mnemonic blindly. Keep anatomical ownership primary. Never mirror a whole character/frame to fix one accessory when it would reverse other established details.

Store hidden prop state internally. An out-of-crop bag does not disappear from the world and does not need an executable visual tag. If a visible shoulder/hand belongs to someone, retain that exact owner binding. A supplied image is evidence to inspect; source text alone does not prove generated-side accuracy.

## Script supervision records

Track approved source/version, scene chronology, line/beat coverage, shot IDs, chosen takes, camera/view, eyelines, action phases, hand/prop states, costume state, relevant light and actual timing. A lined script marks how script portions are covered; a continuity log records matching state/observations. Keep these records linked to the actual assets rather than writing one competing bible per agent.

For every affected pair compare previous exit with next entry. A changed state needs an approved transition/action or an explicit elapsed-time/story change. Physical continuity is not the same as identical screen coordinates.

For generated images inspect accessories, visible hands, prop count/scale/orientation, contact, entrances, background anchors, faces and light. For clips inspect the motion through the whole required action. Record a failed/aborted repair as incomplete; do not describe the intended correction as delivered.

## Coverage and priorities

| Coverage | Job |
|---|---|
| Master | Show the relevant action/geography/relationship coherently |
| Singles/two-shots/OTS | Express intention, interaction and response at useful scale |
| Insert | Supply necessary object/contact/evidence detail |
| Reaction | Show a specific participant processing a known stimulus |
| Cutaway/bridge | Connect information/time/space or support an edit without hiding missing essential action |
| Pickup | Supply a specifically missing piece after reviewing actual coverage |
| Safety take | Additional usable performance/technical option, not a new story beat |
| Handles | Usable material before/after the intended edit boundary |

Map source beats to shots before filling a board. Mark indispensable, useful bridge/reaction and optional beauty shots. Remove redundant coverage; provide justified holds rather than fabricate events. A nine-cell grid or ten-sheet request must still preserve source chronology, required beats and scene boundaries. Clearly distinguish a selected-scene excerpt from a complete episode adaptation.

Coverage matrix: `beat/source span | audience information | necessary shot(s) | optional alternatives | actual usable asset | missing pickup`. A planning row is not usable footage. Preserve gates before production/render work.

## Cut grammar and eye trace

- Cut for a change in information, emotional understanding, meaningful action or deliberate rhythm. A motivated cut has a story/perceptual purpose.
- Plan eye trace: where is attention at the outgoing moment and where should it land next? It may stay near the same region or shift intentionally. Do not force every subject to one fixed screen position.
- Use match on action, shot/reverse-shot and reactions where they preserve causal clarity. A reaction must follow or meaningfully overlap its actual stimulus.
- Use ellipsis to omit understood time/action without losing necessary cause, ownership or contact. Do not hide an unresolved hand transfer behind a cutaway and claim it was covered.
- Treat the 30-degree guideline as a practical option for avoiding unintended jump-like cuts between similar framings, not a universal ban on deliberate jump cuts. Angle, shot size, action and intention all matter.
- Specify outgoing/incoming shape, position, scale or action phase for an actual graphic/action match. A thematic similarity alone is not a verified match cut.
- For J cuts the incoming audio starts before its picture; for L cuts outgoing audio continues over the next picture. Keep audio ownership separate from visual inventory.

Test pairs in sequence, preferably in an animatic or actual edit. Beautiful individual frames can cut badly. A contact sheet alone cannot prove temporal rhythm, lip sync or audio continuity.

## Optional declared-sequence audit

Use `assets/sequence-contract.template.json` only for substantial/repeated structured failures. Populate expectations from approved source/world state, not by extracting them from the candidate being checked. Keep it linked to the existing project record.

The helper checks declared required-beat coverage, frame-local entities versus audio-only owners, stable locks, entry/exit continuity, sourced transition declarations, timing lower bounds, perception restrictions and annotated observed-state mismatches. Observations must identify the actual artifact/version and which keys were visible. An omitted/out-of-crop observation is unknown, not evidence of correctness.

The helper does not read image/video/audio bytes. Its contract PASS never certifies media or owner approval. Use the existing Director handoff validator/project schema alongside it where applicable, not instead of them.
<!-- end-source-module: skills/filmmaking-grammar/references/continuity-coverage-editing.md -->

<!-- source-module: skills/filmmaking-grammar/references/drama-pov-performance.md -->
## Source module: references/drama-pov-performance.md

# Drama, POV and performance

## Index
- Dramatic terms and decisions
- Audience knowledge and perception
- Mise-en-scene and proxemics
- Performance progression
- Writer-to-Director handoff

## Dramatic terms and decisions

Treat these as diagnostic tools, not a mandatory story formula.

| Term | Operational meaning | Ask |
|---|---|---|
| Objective | What a character wants in this scene | What outcome are they trying to obtain? |
| Obstacle | What prevents it | Is the resistance visible/understandable? |
| Tactic | How they try to influence the situation | Persuade, evade, charm, intimidate, withdraw, reassure? |
| Subtext | Meaning/intention beyond literal words | What is said versus meant or concealed? |
| Stakes | What matters if the attempt succeeds/fails | Why does this consequence matter to this person? |
| Beat | A useful unit/change of action or dramatic intention | What new action/information does it contain? |
| Reversal | A meaningful change in expected direction | Does the source actually support a turn? |
| Setup/payoff | Earlier preparation and a later meaningful return | Is the connection legible without overexplaining? |
| Entry/exit state | Relevant emotional/information/action state at boundaries | What carries into the next shot/scene? |

Resolve what the scene does before choosing shots. A scene can sustain care, waiting, ritual or companionship without a forced reversal. Do not manufacture an obstacle, reveal, extra object or dialogue to fill a framework or grid.

For a locked screenplay, identify the intended action, tactic and subtext without changing words. When words appear to conflict with approved character facts, flag the material contradiction with a concrete option instead of silently rewriting. Ordinary performance/camera choices remain autonomous within approved scope.

## Audience knowledge and perception

- **Objective viewpoint:** present externally observable action; avoid automatically treating every camera as one character's eyes.
- **Subjective viewpoint:** organise image/sound through a specified character's perception. Establish whose experience and what sensory evidence permits it.
- **Restricted information:** withhold what the scene intends to reveal later. Cropping is useful only if it does not remove a required current fact.
- **Dramatic irony:** allow audience knowledge to differ from a character's knowledge where supported. Do not make characters react to information available only to viewers.
- **Reveal order:** record when the audience first receives each important fact and which shots depend on it.

Project-specific example: Naina's blindness permits hearing/touch-led attention, not visual tracking of a prop, person or new architecture. A normal visible image of her face is not her visual POV. For an audience-only Krishna appearance, villagers continue their own source-supported behaviour; they do not look at, bow to or recognise him unless the actual scene explicitly permits it. Reconcile current exceptions rather than applying this to every mythology image.

Distinguish offscreen location from invisibility. Someone outside the crop may still be visible to the characters; someone supernatural may be visible to the audience but not to them. Record that difference internally without adding absent cast to visual bindings.

## Mise-en-scene and proxemics

Coordinate performers, setting, objects, costume, light and movement as an expressive arrangement. Use proxemics to assess distance, access, ownership and intrusion. Design around the approved world, not by repositioning characters whenever a more attractive composition occurs.

Example: an already standing visitor and seated householder can imply unequal access/status through height, distance and threshold position. A low angle alone does not prove power. Do not default every villain to darkness or every compassionate scene to warm light.

Keep background behaviour motivated. Crowd spacing, routes and attention have jobs: access, pressure, routine or witness response. Background activity must not obscure essential action or reveal something too early. Do not choreograph unanimous reactions without a shared stimulus.

## Performance progression

Plan stimulus -> perception -> processing -> response, allowing overlap when natural. Use a listening beat, processing pause, change in tactic or purposeful stillness rather than a new exaggerated expression on every line.

Carry breath, physical tension, interrupted gestures and emotional knowledge across cuts. Define the selected still instant; a still cannot show several successive reactions. For video describe the feasible progression from its actual start state. Keep reaction latency an intention/estimate until actual timing is inspected; do not assign identical artificial pauses to all characters.

Do not infer personality from an adjective list alone. Use current character profiles and actual scene intention. Preserve a gentle character's gentleness during a firm response; grief does not require tears, anger does not require shouting, and silence can be an action.

## Writer-to-Director handoff

For a substantive scene pass source/version, locked dialogue, intended objective/tactic/subtext, essential beats, audience knowledge, perception constraints, entry/exit states and permitted creative freedom. Keep it concise and in the existing project record. Do not paste the whole screenplay into every prompt or force film-prompt formatting into ordinary screenplay prose.

For a small rewrite use only the affected fields. Keep interpretation separate from owner-approved facts and production timing separate from unmeasured reading-time estimates.
<!-- end-source-module: skills/filmmaking-grammar/references/drama-pov-performance.md -->

<!-- source-module: skills/filmmaking-grammar/references/examples-checks.md -->
## Source module: references/examples-checks.md

# Examples and checks

## Index
- Twelve application examples
- Review sequence
- Repair and adoption

## Twelve application examples

These are teaching cases, not new project canon or production-tested quality claims. Project-specific names illustrate existing constraints only; current source and approved assets take priority.

| Area | Weak/incorrect approach | Better application and check |
|---|---|---|
| Dramaturgy/subtext | Film a helpful speech as pure warmth despite established manipulation | Identify literal reassurance and concealed tactic; use supported timing, access and reaction without changing locked words |
| POV/knowledge | Naina visually scans for an unseen arrival; villagers react to audience-only Krishna | Let her orient to source-supported sound/touch; keep villagers' attention consistent with their actual knowledge |
| Mise-en-scene/proxemics | Add a dark throne to make a visitor powerful | Use existing threshold, standing/seated relationship and permitted distance; do not redesign the house |
| Continuity | Move a right-side bag to image-right in every view | Maintain anatomical ownership and project it through the actual front/rear/oblique camera; inspect each output |
| Editorial grammar | Produce isolated beautiful portraits without a usable cut | Specify information/action at outgoing/incoming instants and test eye trace, geography and emotional progression |
| Coverage | Fill nine cells with versions of the same smile, omit the key transfer | Cover required cause/contact/reaction and useful holds; mark optional alternatives separately |
| Performance | Reset fear to neutral on each reverse; respond before hearing the line | Carry entry/exit emotion and allow perception/processing before response, respecting real timing |
| Optics/motion | Replace a locked static shot with a dolly and call it a zoom | Distinguish translation, field of view and focus; preserve the source camera and use only permitted movement |
| Light/colour | Add warmer rims to an fc image; apply a camera-log transform to an ordinary generated PNG | Preserve source lighting for fc; determine actual input interpretation and inspect final matching |
| Sound perspective | Give every distant speaker dry close-mic sound; make cast hear the score | Separate represented source, listener and acoustic distance; keep non-diegetic score outside character perception |
| Motif/grandeur | Invent new towers, move the banyan or add smoke to make a locked temple grand | Keep master anchors; use scale cues, deep processional staging, purposeful reveals and supported sound |
| Animatic/finishing | Call a still grid a timed animatic or native 4K sequence | Assemble real timings/audio where requested; inspect actual duration, motion, per-cell/export dimensions and delivery specs |

### Worked local insert

Synthetic source: a repairer hands a supported wrapped clock to a customer. The crop shows only their hands, the clock and the counter.

Bad: include both full outfits, a third listener, every shelf and the story synopsis.

Better: bind the two hand owners, relevant clock/wrapping and exact counter view. Select first secure shared contact as the still instant; retain previous owner internally until the transfer is complete. A next-shot entry where the customer owns the parcel is valid after the completed action, not before it. In video, allow enough real time to establish grip and release; inspect the actual fingers/support and transition.

### Worked perception and sound

Project-specific example: a bell rings while Naina pauses at a known threshold. Use the source sound to motivate her head turn; keep her eyes lowered/unfocused. Start the bell before its architectural insert as a proposed J cut when useful. Do not show a normal optical POV of the bell as if she saw it, and do not put a bell, crowd or invisible Krishna in her facial close-up just because they exist elsewhere in the scene.

### Worked grandeur

Given an approved temple master, first identify shikhar profile, banyan position, entrance/courtyard/sanctum connections, river side and permitted crowd routes. Build wide geography -> small human scale -> tactile/private response -> developed crowd/architecture reveal -> emotional relationship. This is a proposed structure, not a compulsory nine-shot recipe. If the master is missing, continue abstract coverage planning but resolve essential references before claiming a matched location generation.

### Worked timing

An approved recorded line is 8.2 seconds; its assigned shot is 5 seconds. Keep words intact. If authorised, carry the line across a reaction with a coherent L cut, extend the shot, or propose a different edit allocation. Do not silently time-compress the actor or claim the plan is synced. Estimated pauses and handles must be labelled and kept separate from measured source duration.

## Review sequence

1. Read requested scope/source/version and locked words/assets.
2. Review dramatic objective, intended inference, POV/perception and reveal order.
3. Review shot-to-beat coverage, chosen instant, state/contact and cut connections.
4. Review local inventory/bindings, camera projection, identity, world/master and light.
5. Review actual generated frames for visible violations, not just the plan's correctness.
6. Review actual time/motion/audio and final edit/export for domains assigned to the task.
7. Label PASS/FAIL/PENDING with evidence extent; keep owner approval separate.

Use independent forward tests when authorised and useful. For a micro-edit, perform a local self-check instead of launching a full review team. Text-only or annotated-state tests cannot establish measured film quality.

## Repair and adoption

Fix the smallest applicable region/shot/state and recheck its neighbours/dependencies. Do not repair an accessory by mirroring the whole person or regenerate an approved location to hide a mismatch. Keep a failed/aborted image-edit attempt pending. A tool call returning an asset is not acceptance.

Record actual useful reusable corrections with source, scope, evidence type and limits through authorised persistence. Keep research transfers proposed until relevant evidence supports adoption. Do not claim that a saved rule automatically trains a model, inspects every chat or creates a recurring task.
<!-- end-source-module: skills/filmmaking-grammar/references/examples-checks.md -->

<!-- source-module: skills/filmmaking-grammar/references/optics-light-colour.md -->
## Source module: references/optics-light-colour.md

# Optics, light and colour

## Index
- Lens and camera language
- Lighting organisation and measurement
- Image/shot matching
- Colour-managed finishing

## Lens and camera language

Specify image relationships first; use numbers only when meaningful to the actual camera/tool.

| Term | Meaning for planning | Common failure |
|---|---|---|
| Camera distance/perspective | Camera position changes relative apparent size/relationships | Assign a lens label and assume a perspective match |
| Field of view | Extent shown, dependent on focal length and image format | Compare focal lengths without format/crop |
| Apparent compression | Relative depth appearance associated with the chosen viewpoint/framing | Claim a lens physically moved the objects |
| Depth of field | Range appearing acceptably sharp | Make necessary contact/background evidence unreadable |
| Parallax | Relative apparent shift with camera translation | Treat a moving-camera shot as a flat zoom |
| Rack focus | Intentional focus transfer over time | Put multiple time states in one still |
| Lens breathing | Framing/angle-of-view change associated with focus on some lenses | Treat every focus change as geometrically identical |
| Shutter/motion blur | Temporal rendering of movement | Promise real shutter metadata from an AI image prompt |
| Distortion | Geometric/optical deformation to inspect | Stretch faces and call it a cinematic wide lens |

A dolly translates the camera; a zoom changes field of view without that translation; a rack focus changes focal attention. Combine them only when intentionally requested and feasible. Motivated movement can reveal established information, change relationship or follow action. A static instruction remains static. An approved image-to-video source constrains the opening geometry and compatible movement.

Record camera height/position, direction, crop, primary focus and required readable planes. Keep comparable perspective across coverage where identity/scale continuity depends on it. A prompt's focal length or aperture is an intention, not evidence of a real camera, measured depth of field or model compliance.

## Lighting organisation and measurement

Separate source location, direction, apparent size/softness, contrast/fill, colour relation and exposure. Record stable motivating sources in world coordinates before reverse views. A camera reversal does not move the sun/window.

- **Key/fill relationship:** assess modelling and shadow readability; document whether a ratio refers to source contribution or total illuminated sides before comparing numbers.
- **Dynamic range:** consider the useful dark-to-bright detail in the actual capture/image path; a look adjective does not establish it.
- **Highlight roll-off:** inspect how bright values transition and whether important texture is retained; do not confuse a smooth-looking grade with recovered clipped detail.
- **White balance:** maintain appropriate source/neutral relationships in the intended scene; mixed sources need not all become white.
- **Waveform:** use the selected signal/display mode to inspect luminance/channel distribution as supported.
- **Vectorscope:** inspect colour/chroma relationships using the actual tool configuration; it is not a face-identity or beauty detector.
- **False colour:** use the specific implementation/scale as an exposure aid. Colours/thresholds are not identical across systems, and no single skin reading is correct for every person or look.

Tools measure their actual input signal. Do not apply camera-log exposure targets to an ordinary display-rendered generated PNG. Do not claim sensor latitude, EI, physical CCT or camera settings from an image's appearance alone. Verify current camera/tool details from official documentation when needed.

## Image/shot matching

Compare adjacent shots for source direction, exposure relationship, contrast, skin/material appearance, white balance, background level and highlight/shadow continuity. Preserve the reference's intended appearance, not an automatic enhanced look. For fc keep original lighting unless relighting is explicitly requested.

Inspect identity, anatomy, grain/texture, edge integration, reflections, perspective, occlusion, grounding/contact shadows and any relevant atmosphere. For moving composites include parallax and shadow/contact behaviour through time. An isolated plausible frame does not prove a stable clip.

Keep creative permission scoped: a new palette proposal cannot recolour a locked costume or brass prop. Grandeur does not authorise adding haze, rims or luminous halos to every scene. Distinguish a deliberately stylised scene from a failed photoreal composite.

## Colour-managed finishing

Record actual source colour interpretation, working space/transform, display/output target, look/grade and export tags. Distinguish scene-referred and display-referred images. ACES is one established colour-management/interchange approach; use it when supported and appropriate, not as a mandatory prompt adjective or automatic quality upgrade.

Do not label a display-rendered AI image as camera log/RAW or apply an invented camera input transform to it. Determine actual file metadata/provenance and choose a managed path. A LUT is not a complete colour-management system, and the same LUT on differently encoded sources can yield different results.

Separate technical normalisation/matching from creative grading. Preserve strict source light/look where required. Check final output on the intended viewing path; do not claim calibrated/HDR/Rec.709/ACES delivery solely because those strings appear in a prompt. Keep mastering values based on the actual platform/client specification.
<!-- end-source-module: skills/filmmaking-grammar/references/optics-light-colour.md -->

<!-- source-module: skills/filmmaking-grammar/references/sound-score.md -->
## Source module: references/sound-score.md

# Sound perspective and score

## Index
- Source and listener
- Sound terms
- Spot to picture and performance
- Handoff and evidence

## Source and listener

For each meaningful sound establish source, listener, distance/direction, environment, onset/end and narrative role. Distinguish audience hearing from what a character can hear. A subjective mix can emphasise available cues; it does not grant unsupported supernatural hearing or reveal inaccessible information.

Project-specific example: Naina may orient to a cane tap, approaching footsteps, breathing or a voice where the scene supplies it. Keep her response sound/touch-led. Do not translate an audio cue into visual tracking. If a divine sound is audible only to Naina, keep other participants' reactions consistent with that permission.

## Sound terms

| Term | Practical meaning | Check |
|---|---|---|
| Diegetic/source sound | Its source belongs to the story world | It may be on/offscreen; post-created Foley can still represent it |
| Non-diegetic sound | Outside the characters' ordinary story-world hearing, such as score | Do not make a character react to background score |
| Ambience | Environmental sound bed/activity | Match actual place, time and continuity |
| Room tone | The location's sustained acoustic/noise character | Use suitable continuity under dialogue/edit gaps, not dead digital silence by default |
| Foley | Performed/recreated action-linked sounds | Synchronise actual footsteps, cloth, handling and contact |
| Acoustic perspective | Heard distance, direction and environmental response | A distant figure should not sound unintentionally close/dry |
| Reverberation | Sound decay/reflections in a space | Courtyard, small room and sanctum need not share one tail |
| Wild line/track | Separately recorded material for editorial needs | Keep exact words, source and intended placement |
| Prelap/J cut | Incoming sound precedes its incoming image | Specify onset and the actual source |
| L cut | Outgoing sound continues over the next image | Keep continuing source/perception coherent |
| Leitmotif | Recurring musical idea associated with a story element | Transform with context without announcing a hidden identity early |
| Counterpoint | Music intentionally differs from surface action/emotion | Require a dramatic reason rather than random mismatch |

Classify sound by represented story relationship, not simply by when it was recorded or added. A bell effect created in post can remain diegetic; a score is not heard by the cast merely because it overlaps their scene.

## Spot to picture and performance

For each cue record beat/line trigger, entry/exit, source/listener, intensity/perspective, dialogue interaction and edit destination. Keep actual audio duration/sync separate from target/estimated timing. A music prompt cannot guarantee frame-accurate hits, locked BPM, readable lyrics or a seamless loop.

Preserve breaths, listening, processing and meaningful silence. Do not score every gesture, make every emotion swell, or use a villain motif before the audience should recognise its implication. Use music to support, counterpoint, foreshadow, conceal or release only where the source/intention supports it.

For dialogue keep approved words exact, correct speaker and on/offscreen role. Keep performance directions outside locked spoken words unless the active dubbing contract explicitly permits inline cues. A sound-only speaker is not visual inventory. A close-up image cannot verify pronunciation, lip sync, timing or vocal identity.

For sound realism prefer the user's approved assets/recordings and actually available tools. Do not promise recording, generation, stems or sound-library licences without execution/evidence. Keep source attribution/licensing in production records where relevant; avoid generic warnings in the user's creative flow.

## Handoff and evidence

Share `source/version | cue/line ID | picture/timebase | represented source | listener/perception | timing basis | perspective/environment | score/SFX/dialogue role | stems/take/version | actual review evidence`. Reuse the Music Director's cue/package schema and existing project record; do not create another soundtrack canon.

For an animatic, timing placeholders and scratch sounds must be labelled. For final media, listen to the actual mix and assigned stems where needed, check dialogue intelligibility, synced actions, continuity, unwanted voices/artifacts and specified loudness/peaks. No universal LUFS number applies to every deliverable; use the actual client/platform specification. Do not mark unlistened sound as reviewed.
<!-- end-source-module: skills/filmmaking-grammar/references/sound-score.md -->

<!-- source-module: skills/filmmaking-grammar/references/source-notes.md -->
## Source module: references/source-notes.md

# Source notes

Sources inspected 22 November 2026. These support vocabulary/professional practice, not a measured claim that this workflow improves generated films. Proposed examples, checklists and handoff fields are this skill's synthesis. Do not claim an exhaustive literature review or current product support from a dated note.

1. **ScreenSkills, Script Supervisor skills.** Source breakdowns, timings, composition, screen direction and eyelines. https://www.screenskills.com/skills-checklists/scripted-film-and-tv/script-supervisor-department/script-supervisor-skills/
2. **Los Angeles Script Supervisors Network.** Practitioners' account of coverage, matching, action/dialogue continuity and communication with editorial. https://lassn.org/
3. **Adobe, Continuity editing.** Professional teaching on spatial relationships, eye trace and continuity techniques; these are craft conventions, not inviolable laws. https://www.adobe.com/creativecloud/video/hub/ideas/what-is-continuity-editing-in-film.html
4. **Adobe, J and L cuts.** Incoming sound before its image versus outgoing sound continuing across the cut. https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-j-cuts-and-l-cuts.html
5. **Adobe, Diegetic/non-diegetic sound.** Story-world source distinction. Apply that distinction rather than assuming all post-created sound is non-diegetic. https://www.adobe.com/creativecloud/video/hub/ideas/diegetic-vs-non-diegetic-sound.html
6. **ARRI, ACES image science.** Scene/display image states and colour-management workflow. Do not turn a managed system into a magic look or apply an unverified camera transform to display-rendered generated imagery. https://www.arri.com/en/learn/camera-systems/image-science/about-aces
7. **Academy/ASWF ACES documentation.** Consult current documentation for actual production implementation/version details. https://docs.acescentral.com/
8. **ARRI, ALEXA Classic SUP 11 pocket guide.** A concrete manufacturer's example of exposure-assist/false-colour operation; not a universal threshold chart for all cameras or generated images. https://www.arri.com/resource/blob/76212/703c25ee4e321db2cf47bd6f35a98dd6/alexa-classic-sup-11-0-pocket-guide-data.pdf

Keep fundamental craft explanations distinct from scientific audience-effect claims. Use current official documentation before making software/camera/model-specific capability claims. No thresholds, fees, APIs or platform delivery limits are asserted by this source list.
<!-- end-source-module: skills/filmmaking-grammar/references/source-notes.md -->
