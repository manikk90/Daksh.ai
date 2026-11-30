# Reference input preflight

Use for actual image-to-video input preparation or a suspected framing mismatch; routine `fm`/`pm` text edits need no extra read or ceremony.

1. Confirm the reference's approved role: opening frame, final frame, identity, environment or palette. A final-frame reference must not silently become the opening frame.
2. Inspect actual dimensions and the selected interface's ratio handling before generation. Runway documents auto-cropping for some ratio mismatches; third-party routes may differ. Identify lost frame-edge content before submitting.
3. Preserve approved crop, visible inventory, hands, exact tag bindings, geography and Naina's applicable perception/reveal rules. Do not automatically crop, extend, reframe or replace the reference. Resolve the input preparation within existing authority.
4. For a matching opening-frame route, use that image as the appearance anchor and keep text focused on the necessary action, timing and camera movement. Retain the user's exact relevant tags, supplied shot ID and terminal dialogue; generic model advice cannot remove these locks.
5. Inspect the generated output separately. Input checks cannot certify likeness, geometry, motion or native resolution.

Sources checked 29 October 2026: https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide (Gen-4.5-oriented guidance) and https://docs.dev.runwayml.com/assets/inputs/ (interface-specific crop behavior). Publication dates unavailable. This is a preflight rule, not a new capability announcement or a measured fidelity gain.


## Optional checked role contract — 8 November 2026

For a multi-reference Mapping packet, declare `reference_role` and `transfer_fields` on each actual or proposed binding, and `input_slot` for opening/final frames. Run `scripts/validate_handoff.py` against the current run/scene/artifact IDs. Legacy packets remain valid; a packet without role declarations has **not** received this role-boundary check.

Use `face_identity` → `["facial_identity"]`; `garment` → `["wardrobe", "garment_details"]`; `palette` → `["palette"]`; `location` → `["location", "geography"]`; `prop` → `["prop_design"]`; `composition` → permitted subset of `["crop", "camera", "blocking", "pose"]`. Endpoint roles `opening_frame`/`final_frame` permit the relevant subset of `["crop", "camera", "blocking", "pose", "lighting", "wardrobe", "visible_inventory"]` and must use the identically named input slot. Other roles use no slot or `reference`.

Example: Naina's face sheet supplies facial identity; the approved target supplies pose, outfit, hair arrangement, light and composition. Do not put `lighting` or `wardrobe` in the face sheet's transfer list. Boundary: an explicitly requested costume change may come from an independently authorized garment reference; face-only does not prohibit that request. The final-frame role cannot be relabelled as an opening input merely for a route's convenience. Do not force a route lacking the required endpoint support.

Source/date/scope: supplied 1 November face-only correction and current 8 November user identity instructions, plus preserved endpoint preflight checked 29 October. This implements declared-contract enforcement, not a newly researched model capability. Validation: `test_handoff_reference_roles.py` (10 methods) exercises actual/proposed Mapping integration, allowed, excess-transfer, endpoint-swap, incomplete, duplicate and legacy declarations. Actual source inspection, tool attachment roles, likeness, light, motion and endpoint fidelity remain independent pending media/tool checks.
