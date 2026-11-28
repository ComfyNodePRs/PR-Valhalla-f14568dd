"""Named port sections and prompt-supplied labels, independent of ComfyUI."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from batch_text import ValhallaBatchText, PORT_NAME_OPTION

def heading(name):
    return f"---------------- {name} ----------------\n\n"

class PortNameSeparatorTests(unittest.TestCase):
    def join(self, labels=None, **kwargs):
        return ValhallaBatchText.join_text(
            [PORT_NAME_OPTION], [""],
            input_labels=[json.dumps(labels or {}, ensure_ascii=False)],
            **kwargs,
        )

    def test_exact_format_and_order(self):
        self.assertEqual(self.join({"TEXT:0": "test123", "TEXT:1": "Acting"},
            input_order=['["TEXT:1","TEXT:0"]'],
            **{"TEXT:0": ["First"], "TEXT:1": ["Second"]}),
            (heading("Acting")+"Second\n\n"+heading("test123")+"First",))

    def test_native_list_one_section_and_multiline_preserved(self):
        self.assertEqual(self.join({"TEXT:0": "Scene"}, TEXT_LIST=[["A", "B\nC"], "D"],
            **{"TEXT:0": ["E"]}),
            (heading("TEXT_LIST")+"A\n\nB\nC\n\nD\n\n"+heading("Scene")+"E",))

    def test_native_list_reordered(self):
        self.assertEqual(self.join({"TEXT:0": "test123"}, TEXT_LIST=["A","B"],
            input_order=['["TEXT:0","TEXT_LIST"]'], **{"TEXT:0": ["C"]}),
            (heading("test123")+"C\n\n"+heading("TEXT_LIST")+"A\n\nB",))

    def test_stale_missing_and_invalid_labels(self):
        self.assertEqual(self.join({"TEXT:0": "", "TEXT:1": 3, "TEXT:9": "Disconnected"},
            **{"TEXT:0": "A", "TEXT:1": "B"}),
            (heading("TEXT:0")+"A\n\n"+heading("TEXT:1")+"B",))
        for raw in ["not JSON", "[]", "null", "42", "{}"]:
            result = ValhallaBatchText.join_text(PORT_NAME_OPTION, input_labels=raw,
                                               **{"TEXT:0": "A"})
            self.assertEqual(result, (heading("TEXT:0")+"A",))

    def test_no_values_and_connected_empty(self):
        self.assertEqual(self.join(), ("",))
        self.assertEqual(self.join(TEXT_LIST=[]), ("",))
        self.assertEqual(self.join({"TEXT:0": "empty"}, **{"TEXT:0": [""]}),
                         (heading("empty"),))

    def test_unicode_and_multiline_label(self):
        self.assertEqual(self.join({"TEXT:0": "Mára 🌟\nref"}, **{"TEXT:0": "Text"}),
                         (heading("Mára 🌟 ref")+"Text",))

    def test_preview_and_log_use_exact_same_text(self):
        with tempfile.TemporaryDirectory() as folder:
            result = self.join({"TEXT:0": "test123"}, show_preview=[True],
                               write_log=[True], log_folder=[folder],
                               **{"TEXT:0": ["Hello"]})
            expected = heading("test123")+"Hello"
            self.assertEqual(result["result"], (expected,))
            self.assertEqual(result["ui"]["text"], [expected])
            self.assertIn(expected, Path(result["ui"]["log_path"][0]).read_text(encoding="utf-8"))

    def test_non_named_modes_ignore_labels(self):
        self.assertEqual(ValhallaBatchText.join_text("Comma (, )",
                         input_labels='{"TEXT:0":"Title"}',
                         **{"TEXT:0":"A", "TEXT:1":"B"}), ("A, B",))

    def test_schema_preserves_old_widget_positions(self):
        schema = ValhallaBatchText.INPUT_TYPES()
        self.assertEqual(list(schema["optional"])[-1], "input_labels")
        self.assertEqual(schema["optional"]["input_labels"][1]["default"], "{}")

if __name__ == "__main__":
    unittest.main()
