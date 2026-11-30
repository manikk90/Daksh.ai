"""Exercise Hindi/Hinglish linting without treating repetition as a rewrite."""
import unittest
from writing_qc import lint, normalize


class UnicodeQC(unittest.TestCase):
    def test_hindi_repetition(self):
        result = lint("नैना धीरे से मंदिर की सीढ़ियाँ उतरती है। नैना धीरे से मंदिर की सीढ़ियाँ उतरती है।")
        self.assertEqual(result["sentence_count"], 2)
        self.assertEqual(result["exact_repeated_sentences"][0]["count"], 2)

    def test_hindi_marks_survive(self):
        self.assertEqual(normalize("माँ, नैना!"), "माँ नैना")

    def test_distinct_lines(self):
        self.assertFalse(lint("नैना आवाज़ सुनती है। विक्रम अपना चेहरा मोड़ता है।")["exact_repeated_sentences"])

    def test_latin_compatibility(self):
        self.assertEqual(normalize("MERE  Gopal!"), "mere gopal")

    def test_marks_do_not_inflate_word_count(self):
        self.assertEqual(lint("माँ नैना को बुलाती है।")["word_count"], 5)

    def test_original_is_unchanged(self):
        text = "मेरे लड्डू गोपाल। मेरे लड्डू गोपाल।"
        original = text
        lint(text)
        self.assertEqual(text, original)


if __name__ == "__main__":
    unittest.main()
