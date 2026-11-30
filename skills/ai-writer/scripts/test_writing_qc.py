#!/usr/bin/env python3
from writing_qc import lint


def test_flags_canned_phrase_and_repetition() -> None:
    text = (
        "In today's fast-paced world, this matters. "
        "We use the system carefully. We use the system carefully. "
        "This system is clear. This system is useful. This system is specific. "
        "This system is final."
    )
    result = lint(text)
    assert "in today's fast-paced world" in result["flagged_phrases"]
    assert result["exact_repeated_sentences"]
    assert result["repeated_sentence_starts"]


def test_clean_text_is_not_overflagged() -> None:
    text = "The train stops outside Hisar. Meera checks the empty platform, folds the letter once, and walks home without calling anyone."
    result = lint(text)
    assert result["flagged_phrases"] == []
    assert result["exact_repeated_sentences"] == []


if __name__ == "__main__":
    test_flags_canned_phrase_and_repetition()
    test_clean_text_is_not_overflagged()
    print("PASS")
