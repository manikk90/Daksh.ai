---
name: filmmaking-grammar
description: "Plan and review film scenes using dramaturgy, POV/audience knowledge, mise-en-scene, spatial/action continuity, editorial grammar, coverage priorities, performance progression, optics, lighting/exposure, sound perspective, motifs/grandeur, timed animatics and technical finishing. Use for scene development, substantive shot/storyboard planning, continuity repairs, editability audits, sound/score spotting, previs/animatics and final delivery checks. Preserve approved source, identities, exact tags, world geometry, dialogue and existing production gates. Includes operational rules, examples, handoff fields and a declared-sequence audit helper; text checks never certify generated media."
---

# Film Grammar and Continuity

Apply film language to the actual story and requested artifact. Coordinate with the active Writer, Director, Art Direction, Location, Music and Editor workflows. Keep their existing approval gates and one authoritative project record. Do not create new screenplay, design or render approvals merely by loading this skill.

## Load only the needed layer

| Task | Read |
|---|---|
| Scene writing, POV or acting | [Drama, POV and performance](references/drama-pov-performance.md) |
| Shot planning, continuity or editability | [Continuity, coverage and editing](references/continuity-coverage-editing.md) |
| Lens, camera, lighting or colour consistency | [Optics, light and colour](references/optics-light-colour.md) |
| Sound perspective, dialogue or scoring | [Sound and score](references/sound-score.md) |
| Timed board, production priorities or delivery | [Animatic and finishing](references/animatic-finishing.md) |
| Concrete application and QC repair | [Examples and checks](references/examples-checks.md) |
| Attribution or factual boundaries | [Source notes](references/source-notes.md) |
| Repeated structured continuity/coverage failure | Optional [sequence template](assets/sequence-contract.template.json) and `scripts/audit_sequence.py` |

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
