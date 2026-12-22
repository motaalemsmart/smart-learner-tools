import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABS = {
    "fundamentals": ROOT / "programming-fundamentals-course" / "index.html",
    "php": ROOT / "php-course" / "index.html",
    "android": ROOT / "android-app-course" / "index.html",
}

class InteractiveLabsTests(unittest.TestCase):
    def source(self, name):
        return LABS[name].read_text(encoding="utf-8")

    def test_all_labs_are_arabic_rtl_responsive_and_link_back(self):
        for name, path in LABS.items():
            with self.subTest(lab=name):
                src = self.source(name)
                self.assertIn('<html lang="ar" dir="rtl">', src)
                self.assertIn('name="viewport"', src)
                self.assertIn("@media(max-width:850px)", src)
                self.assertIn("https://motaalemsmart.wordpress.com/learn-programming/", src)
                self.assertIn("localStorage.setItem", src)
                self.assertIn('id="lessonList"', src)
                self.assertIn('id="check"', src)

    def test_each_lab_has_twelve_practical_activities(self):
        for name in LABS:
            with self.subTest(lab=name):
                src = self.source(name)
                self.assertIn("const lessons=", src)
                self.assertIn("12 نشاطًا عمليًا", src)

    def test_fundamentals_uses_isolated_javascript_runner(self):
        src = self.source("fundamentals")
        self.assertIn("frame.sandbox='allow-scripts'", src)
        self.assertIn("new Function", src)
        self.assertIn('id="editor"', src)
        self.assertIn("console.log", src)

    def test_php_lab_discloses_limited_simulator_and_real_runtime_option(self):
        src = self.source("php")
        self.assertIn("محاكي تعليمي", src)
        self.assertIn("لا يدّعي تشغيل PHP كاملًا", src)
        self.assertIn("https://onecompiler.com/php", src)
        self.assertIn("function phpRun", src)
        self.assertNotIn("eval(", src)

    def test_android_lab_has_live_ui_builder_and_kotlin_sample(self):
        src = self.source("android")
        for element in ("screenTitle", "screenSubtitle", "buttonLabel", "phoneBody", "kotlin", "showImage", "inputEnabled"):
            self.assertIn(f'id="{element}"', src)
        self.assertIn("function generateKotlin", src)
        self.assertIn("https://developer.android.com/studio", src)
        self.assertIn("ليس محاكي Android", src)

    def test_embedded_javascript_syntax(self):
        for name, path in LABS.items():
            with self.subTest(lab=name):
                src = path.read_text(encoding="utf-8")
                scripts = re.findall(r"<script>(.*?)</script>", src, re.I | re.S)
                self.assertTrue(scripts)
                with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as handle:
                    handle.write(scripts[-1])
                    handle.flush()
                    result = subprocess.run(["node", "--check", handle.name], capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)

if __name__ == "__main__":
    unittest.main()
