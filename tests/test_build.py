"""Run from the repo root: python -m unittest discover tests"""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build  # noqa: E402

EXAMPLE = json.loads((ROOT / "examples" / "deals.json").read_text(encoding="utf-8"))


def first_item(data):
    return data["lists"][0]["sections"][0]["items"][0]


class BuildTest(unittest.TestCase):
    def test_example_is_valid(self):
        self.assertEqual(build.problems(EXAMPLE), [])

    def test_page_round_trips_the_data(self):
        page = build.build(EXAMPLE)
        block = build.DATA_BLOCK.search(page)[2]
        self.assertEqual(json.loads(block), EXAMPLE)
        self.assertIn("<title>Desk upgrade buy list</title>", page)

    def test_script_close_in_a_name_cannot_end_the_data_block(self):
        data = copy.deepcopy(EXAMPLE)
        first_item(data)["name"] = "Widget </script><script>alert(1)</script>"
        page = build.build(data)
        self.assertEqual(page.count("</script>"), 2)  # the data block and the page script, nothing else
        self.assertEqual(json.loads(build.DATA_BLOCK.search(page)[2]), data)

    def test_bad_rows_are_reported(self):
        data = copy.deepcopy(EXAMPLE)
        item = first_item(data)
        item.update(verdict="great", price="$279", url="javascript:alert(1)", history={"low": 9, "high": 5})
        found = "\n".join(build.problems(data))
        for word in ("verdict", "price", "url", "history"):
            self.assertIn(word, found)

    def test_list_ids_must_be_unique_slugs(self):
        data = copy.deepcopy(EXAMPLE)
        data["lists"][1]["id"] = data["lists"][0]["id"]
        self.assertTrue(any("twice" in p for p in build.problems(data)))
        data["lists"][1]["id"] = "My Gifts"
        self.assertTrue(any("lowercase" in p for p in build.problems(data)))


if __name__ == "__main__":
    unittest.main()
