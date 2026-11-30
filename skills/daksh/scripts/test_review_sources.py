import unittest
from review_sources import audit


class ReviewSources(unittest.TestCase):
    def row(self, identity, kind, **extra):
        return {"id": identity, "kind": kind, "locator": "test:" + identity, **extra}

    def test_roles_are_separate(self):
        kinds = ["direct_user", "retrieved_user_summary", "assistant_report", "third_party", "proposal", "inspected_output", "query_echo"]
        out = audit({"sources": [self.row(str(i), kind) for i, kind in enumerate(kinds)]})
        self.assertEqual(out["correction_source_candidates"], ["0", "1"])
        self.assertEqual(out["inspected_outputs"], ["5"])
        self.assertEqual(out["excluded_query_echoes"], ["6"])

    def test_mislabeled_echo(self):
        out = audit({"sources": [self.row("echo", "retrieved_user_summary", query_echo=True)]})
        self.assertFalse(out["correction_source_candidates"])

    def test_partial_never_advances(self):
        out = audit({"sources": [self.row("s", "retrieved_user_summary")], "complete": True, "saved": True})
        self.assertFalse(out["complete_history_checkpoint_may_advance"])
        self.assertFalse(out["research_checkpoint_may_advance"])

    def test_duplicate_ids_rejected(self):
        with self.assertRaises(ValueError):
            audit({"sources": [self.row("a", "direct_user"), self.row("a", "proposal")]})

    def test_missing_kind_rejected(self):
        with self.assertRaises(ValueError):
            audit({"sources": [{"id": "a", "locator": "test"}]})

    def test_empty_is_partial(self):
        self.assertEqual(audit({})["coverage"], "bounded_partial")

    def test_malformed_packet_rejected(self):
        with self.assertRaises(ValueError):
            audit([])

    def test_unhashable_kind_rejected(self):
        with self.assertRaises(ValueError):
            audit({"sources": [self.row("bad", [])]})

if __name__ == "__main__":
    unittest.main()
