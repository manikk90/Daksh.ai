"""Source-role and per-final file mapping regressions; no media-quality claims."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_media_contract.py"
SPEC = importlib.util.spec_from_file_location("media_contract", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
validate = MODULE.validate


def fixture() -> dict:
    """Two requested finals may intentionally share one selected base source."""
    return {
        "phase": "delivery",
        "sources": [{"id": "original", "roles": ["base", "identity"], "inspected": True},
                    {"id": "title", "roles": ["title"], "inspected": True}],
        "requests": [{"id": "first", "base_source_id": "original", "references": [{"source_id": "title", "role": "title"}]},
                     {"id": "second", "base_source_id": "original"}],
        "outputs": [{"id": "out1", "request_id": "first", "path": "one.png", "inspected": True},
                    {"id": "out2", "request_id": "second", "path": "two.png", "inspected": True}],
    }


class MediaContractTests(unittest.TestCase):
    """Validate declared maps, including distinct-path evidence boundaries."""

    def test_shared_base_source_with_distinct_finals(self) -> None:
        result = validate(fixture(), Path("."))
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["pending"], [])

    def test_duplicate_final_file_rejected(self) -> None:
        data = fixture()
        data["outputs"][1]["path"] = "one.png"
        self.assertTrue(any("duplicates out1" in x for x in validate(data, Path("."))["errors"]))

    def test_relative_alias_final_file_rejected(self) -> None:
        data = fixture()
        data["outputs"][1]["path"] = "subdir/../one.png"
        self.assertTrue(any("duplicates out1" in x for x in validate(data, Path("."))["errors"]))

    def test_absolute_alias_final_file_rejected(self) -> None:
        data = fixture()
        with tempfile.TemporaryDirectory() as directory:
            data["outputs"][1]["path"] = str(Path(directory, "one.png"))
            self.assertTrue(any("duplicates out1" in x for x in validate(data, Path(directory))["errors"]))

    def test_existing_symlink_final_file_rejected(self) -> None:
        data = fixture()
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "one.png").write_text("declared fixture, not image")
            Path(directory, "two.png").symlink_to("one.png")
            self.assertTrue(any("duplicates out1" in x for x in validate(data, Path(directory), True)["errors"]))

    def test_title_reference_cannot_supply_identity(self) -> None:
        data = fixture()
        data["requests"][0]["references"][0]["role"] = "identity"
        self.assertTrue(any("role-changing" in x for x in validate(data, Path("."))["errors"]))

    def test_output_count_does_not_establish_source_pairing(self) -> None:
        data = fixture()
        data["outputs"][1]["request_id"] = "first"
        result = validate(data, Path("."))
        self.assertTrue(result["errors"])
        self.assertTrue(any("second" in x for x in result["pending"]))

    def test_missing_final_stays_pending_and_fails_delivery(self) -> None:
        data = fixture()
        data["outputs"].pop()
        result = validate(data, Path("."))
        self.assertTrue(result["errors"])
        self.assertTrue(any("not produced" in x for x in result["pending"]))

    def test_uninspected_media_stays_pending(self) -> None:
        data = fixture()
        data["sources"][0]["inspected"] = False
        data["outputs"][0]["inspected"] = False
        result = validate(data, Path("."))
        self.assertFalse(result["errors"])
        self.assertEqual(len(result["pending"]), 2)

    def test_unresolved_source_is_not_inferred(self) -> None:
        data = fixture()
        data["requests"][0]["base_source_id"] = "missing"
        self.assertTrue(any("unresolved base" in x for x in validate(data, Path("."))["errors"]))

    def test_approval_needs_actual_evidence_declaration(self) -> None:
        data = fixture()
        data["outputs"][0]["approved"] = True
        self.assertTrue(any("approval evidence" in x for x in validate(data, Path("."))["errors"]))

    def test_malformed_roles_and_phase_fail_without_traceback(self) -> None:
        for roles in (None, [{}], [], "base"):
            with self.subTest(roles=roles):
                data = fixture()
                data["sources"][0]["roles"] = roles
                self.assertTrue(validate(data, Path("."))["errors"])
        data = fixture()
        data["phase"] = []
        self.assertTrue(validate(data, Path("."))["errors"])

    def test_check_files_only_verifies_existence(self) -> None:
        data = fixture()
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(len(validate(data, Path(directory), True)["errors"]), 2)
            Path(directory, "one.png").write_text("not an image")
            Path(directory, "two.png").write_text("not an image either")
            self.assertFalse(validate(data, Path(directory), True)["errors"])

    def test_nonobject_contract_returns_failure(self) -> None:
        self.assertTrue(validate([], Path("."))["errors"])


if __name__ == "__main__":
    unittest.main()
