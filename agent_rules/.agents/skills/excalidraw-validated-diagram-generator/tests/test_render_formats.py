"""Output format selection tests for the Excalidraw renderer."""

import contextlib
import importlib.util
import io
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock


SKILL_ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "format_renderer", SKILL_ROOT / "references/render_excalidraw.py"
)
renderer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(renderer)

SVG_MARKUP = '<svg xmlns="http://www.w3.org/2000/svg"><text>한글</text></svg>'


class RenderFormatTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)

        self.root = Path(directory.name)
        self.source = self.root / "diagram.excalidraw"
        shutil.copy(SKILL_ROOT / "templates/architecture-template.excalidraw", self.source)

    def run_cli(self, *arguments):
        stdout = io.StringIO()

        with (
            mock.patch("playwright.sync_api.sync_playwright") as playwright,
            mock.patch("sys.argv", ["render_excalidraw.py", str(self.source), *arguments]),
            contextlib.redirect_stdout(stdout),
        ):
            browser = playwright.return_value.__enter__.return_value.chromium.launch.return_value
            page = browser.new_page.return_value
            page.evaluate.side_effect = [None, {"success": True}]
            svg_element = page.query_selector.return_value
            svg_element.evaluate.return_value = SVG_MARKUP

            renderer.main()

        return svg_element, stdout.getvalue().splitlines()

    def test_default_saves_only_svg(self):
        svg_element, printed = self.run_cli()

        output = self.source.with_suffix(".svg")
        self.assertEqual(output.read_text(encoding="utf-8"), SVG_MARKUP)
        self.assertEqual(printed, [str(output)])
        svg_element.screenshot.assert_not_called()

    def test_png_flag_saves_both_formats(self):
        output = self.root / "custom.svg"
        svg_element, printed = self.run_cli("--output", str(output), "--png")

        png_path = output.with_suffix(".png")
        self.assertEqual(output.read_text(encoding="utf-8"), SVG_MARKUP)
        self.assertEqual(printed, [str(output), str(png_path)])
        svg_element.screenshot.assert_called_once_with(path=str(png_path), omit_background=True)

    def test_png_output_saves_only_png(self):
        output = self.root / "custom.png"

        for extra_arguments in ([], ["--png"]):
            with self.subTest(extra_arguments=extra_arguments):
                svg_element, printed = self.run_cli("--output", str(output), *extra_arguments)

                self.assertEqual(printed, [str(output)])
                self.assertEqual(list(self.root.glob("*.svg")), [])
                svg_element.screenshot.assert_called_once_with(
                    path=str(output), omit_background=True
                )

    def test_unsupported_suffix_is_rejected(self):
        stderr = io.StringIO()

        with contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit) as raised:
            self.run_cli("--output", str(self.root / "diagram.jpg"))

        self.assertEqual(raised.exception.code, 1)
        self.assertIn("must end in .svg or .png", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
