"""Run with uv run --with pillow --with numpy --with fonttools python -m unittest discover -s tests."""
import unittest
from argparse import Namespace
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from PIL import Image
from scripts.typeset_poster import typeset_poster


class TypeChecks(unittest.TestCase):
    def check_plate(self, mode, title="鉤𩵜𬁒秋", size=(864, 1152)):
        args = Namespace(input="plate.png", output="test.png", mode=mode, study="02",
                         no_study=mode == "A", title_line1=title[:2], title_line2=title[2:],
                         en_line1="FISHING", en_line2="IN AUTUMN", vertical="", dash_color="")
        with patch.object(Image, "open", return_value=Image.new("RGB", size, "white")), \
             patch.object(Image.Image, "save", autospec=True) as save, redirect_stdout(StringIO()):
            typeset_poster(args)
            save.assert_called_once()
            result = save.call_args.args[0]
            self.assertEqual(result.size, size)
            self.assertLess(result.getextrema()[0][0], 100)
            self.assertEqual(result.getpixel((700, 760)), (255, 255, 255))
            return result

    def test_treatments(self):
        for title in ("鉤𩵜𬁒秋", "雲崖古寺"):
            with self.subTest(title=title):
                a = self.check_plate("A", title)
                b = self.check_plate("B", title)
                self.assertLess(a.getpixel((90, 355))[0], 150)
                self.assertLess(b.getpixel((91, 283))[1], 150)
                self.assertGreater(b.getpixel((91, 283))[0], b.getpixel((91, 283))[1])

    def test_missing_or_incomplete(self):
        for title in ("雲崖古", "鉤𩵜𬁒" + chr(0x10FFFF)):
            with self.assertRaises(ValueError):
                self.check_plate("A", title)

    def test_landscape(self):
        with self.assertRaises(ValueError):
            self.check_plate("B", size=(1152, 864))
