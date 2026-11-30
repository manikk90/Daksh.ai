#!/usr/bin/env python3
"""Exercise declared source-transfer boundaries; does not inspect media."""
import unittest
from validate_handoff import validate_reference_transfer, validate


class ReferenceRoles(unittest.TestCase):
    def test_face_only(self):
        validate_reference_transfer({"reference_role": "face_identity", "transfer_fields": ["facial_identity"]})

    def test_face_does_not_transfer_light(self):
        with self.assertRaises(ValueError):
            validate_reference_transfer({"reference_role": "face_identity", "transfer_fields": ["facial_identity", "lighting"]})

    def test_requested_garment_is_separate(self):
        validate_reference_transfer({"reference_role": "garment", "transfer_fields": ["wardrobe"]})

    def test_endpoint_role_matches_slot(self):
        validate_reference_transfer({"reference_role": "final_frame", "transfer_fields": ["pose"], "input_slot": "final_frame"})
        with self.assertRaises(ValueError):
            validate_reference_transfer({"reference_role": "final_frame", "transfer_fields": ["pose"], "input_slot": "opening_frame"})

    def test_identity_cannot_claim_opening_slot(self):
        with self.assertRaises(ValueError):
            validate_reference_transfer({"reference_role": "face_identity", "transfer_fields": ["facial_identity"], "input_slot": "opening_frame"})

    def test_partial_contract_fails(self):
        for binding in ({"reference_role": "palette"}, {"transfer_fields": ["palette"]}, {"input_slot": "reference"}):
            with self.subTest(binding=binding), self.assertRaises(ValueError):
                validate_reference_transfer(binding)

    def test_duplicate_and_unknown_fail(self):
        for binding in ({"reference_role": "palette", "transfer_fields": ["palette", "palette"]}, {"reference_role": "all", "transfer_fields": ["palette"]}):
            with self.subTest(binding=binding), self.assertRaises(ValueError):
                validate_reference_transfer(binding)

    def mapping_packet(self, proposed=False):
        binding = {"entity_id": "naina", "asset_id": "face-sheet", "bound": not proposed,
                   "binding_evidence": ["synthetic attachment receipt"],
                   "reference_role": "face_identity", "transfer_fields": ["facial_identity", "lighting"]}
        return {"run_id": "test", "scene_version": "v1", "artifact_id": "test-artifact",
                "reviewer": "synthetic", "execution": "self_review", "stage": "mapping",
                "mapping": {"status": "PENDING", "conflicts": [], "pending": ["media"],
                            "entities": [{"entity_id": "naina", "approval": "APPROVED",
                                          "approval_evidence": "synthetic request", "tags": ["@naina-01"],
                                          "inspection": "PENDING", "asset_id": "face-sheet"}],
                            "shots": [{"shot_id": "@s1p1s1", "status": "PENDING", "entity_ids": ["naina"],
                                       "tags": ["@naina-01"], "input_bindings": [] if proposed else [binding],
                                       "proposed_bindings": [binding] if proposed else []}]}}

    def test_actual_mapping_calls_role_check(self):
        with self.assertRaisesRegex(ValueError, "exceeds face_identity"):
            validate(self.mapping_packet(), "test", "v1", "test-artifact")

    def test_proposed_mapping_calls_role_check(self):
        with self.assertRaisesRegex(ValueError, "exceeds face_identity"):
            validate(self.mapping_packet(proposed=True), "test", "v1", "test-artifact")

    def test_legacy_no_role_contract(self):
        validate_reference_transfer({"entity_id": "naina", "asset_id": "sheet", "bound": True})


if __name__ == "__main__":
    unittest.main()
