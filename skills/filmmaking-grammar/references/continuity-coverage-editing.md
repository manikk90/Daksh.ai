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
