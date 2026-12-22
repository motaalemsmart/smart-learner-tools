from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "game-development-course" / "index.html").read_text(encoding="utf-8")

class GameDevelopmentLabTests(unittest.TestCase):
    def test_rtl_cairo_and_academy_return_link(self):
        self.assertIn('<html lang="ar" dir="rtl">', HTML)
        self.assertIn('family=Cairo', HTML)
        self.assertIn('https://motaalemsmart.wordpress.com/learn-programming/', HTML)

    def test_twenty_lessons_are_defined(self):
        block = HTML.split("const lessons = [", 1)[1].split("\n];", 1)[0]
        self.assertEqual(len(re.findall(r'\{title:', block)), 20)

    def test_lessons_include_code_tasks_and_quizzes(self):
        block = HTML.split("const lessons = [", 1)[1].split("\n];", 1)[0]
        self.assertEqual(block.count("code:"), 20)
        self.assertEqual(block.count("task:"), 20)
        self.assertEqual(block.count("q:"), 20)
        self.assertEqual(block.count("why:"), 20)

    def test_progress_is_local_and_namespaced(self):
        self.assertIn("smartLearnerGodotGameProgressV1", HTML)
        self.assertIn("localStorage.setItem", HTML)
        self.assertIn("localStorage.getItem", HTML)

    def test_four_tools_exist_and_recalculate(self):
        for element_id in ["fps", "chance", "tries", "speed", "duration", "width", "height"]:
            self.assertIn(f'id="{element_id}"', HTML)
        self.assertIn("function tools()", HTML)
        self.assertIn("frameResult", HTML)
        self.assertIn("chanceResult", HTML)
        self.assertIn("distanceResult", HTML)
        self.assertIn("aspectResult", HTML)

    def test_no_claim_of_embedded_godot_runtime(self):
        self.assertIn("لا يضم محرر Godot أو مشغل ألعاب مدمجًا", HTML)
        self.assertIn("نزّل Godot", HTML)

    def test_accessible_controls_and_responsive_layout(self):
        self.assertIn('aria-label="قائمة الدروس"', HTML)
        self.assertIn('aria-live="polite"', HTML)
        self.assertIn("@media(max-width:850px)", HTML)

if __(html) {}
