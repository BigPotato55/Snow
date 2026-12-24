from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

from tools.generate_tree import make_tree


class TreeAssetTests(unittest.TestCase):
    def test_asset_is_current_and_valid_svg(self):
        asset = Path(__file__).resolve().parents[1] / "Tree-illustrated.svg"
        svg = asset.read_text(encoding="utf-8")
        self.assertEqual(svg, make_tree())
        self.assertEqual(ET.fromstring(svg).tag, "{http://www.w3.org/2000/svg}svg")


if __name__ == "__main__":
    unittest.main()
