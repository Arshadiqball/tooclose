import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import syntheticdoubt

class SyntheticDoubtTests(unittest.TestCase):
    def test_labels_correct_and_incorrect(self):
        items = syntheticdoubt.generate("port", "443", ["80", "22"])
        self.assertEqual(items[0]["label"], "correct")
        self.assertEqual([item["label"] for item in items[1:]], ["incorrect", "incorrect"])

    def test_wrong_matching_correct_rejected(self):
        with self.assertRaises(ValueError):
            syntheticdoubt.generate("port", "443", ["443"])

    def test_empty_wrongs_rejected(self):
        with self.assertRaises(ValueError):
            syntheticdoubt.generate("port", "443", [])

    def test_blank_wrong_rejected(self):
        with self.assertRaises(ValueError):
            syntheticdoubt.generate("port", "443", [" "])

if __name__ == "__main__":
    unittest.main()
