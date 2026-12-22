import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML = (ROOT / "ai-machine-learning-course" / "index.html").read_text(encoding="utf-8")
README = (ROOT / "ai-machine-learning-course" / "README.md").read_text(encoding="utf-8")

class AiMlLabTests(unittest.TestCase):
    def test_arabic_rtl_cairo_and_back_link(self):
        self.assertIn('<html lang="ar" dir="rtl">', HTML)
        self.assertIn('family=Cairo', HTML)
        self.assertIn('https://motaalemsmart.wordpress.com/learn-programming/', HTML)
    def test_twenty_one_lessons_are_declared(self):
        block = HTML.split("const lessons = [", 1)[1].split("\n];", 1)[0]
        self.assertEqual(len(re.findall(r'\{t:"', block)), 21)
        self.assertIn("21", HTML)
    def test_all_lessons_have_examples_challenges_and_quizzes(self):
        block = HTML.split("const lessons = [", 1)[1].split("\n];", 1)[0]
        self.assertEqual(len(re.findall(r'\bp:', block)), 21)
        self.assertEqual(len(re.findall(r'\bx:', block)), 21)
        self.assertEqual(len(re.findall(r'\bq:', block)), 21)
    def test_interactive_tools_exist(self):
        for item in ["splitBtn", "regBtn", "matrixBtn", "predictBtn"]:
            self.assertIn(item, HTML)
    def test_progress_is_saved_locally(self):
        self.assertIn("smartLearnerAiMlProgressV1", HTML)
        self.assertIn("localStorage.setItem", HTML)
    def test_evaluation_and_responsible_ai_topics_exist(self):
        for item in ["Precision", "Recall", "Cross Validation", "الخصوصية", "فرط التعلّم"]:
            self.assertIn(item, HTML)
    def test_python_runtime_limit_is_documented(self):
        self.assertIn("لا يتضمن المختبر مترجم Python", README)
        self.assertIn("لا ترفع بياناتك إلى خادم", HTML)

if __name__ == "__main__":
    unittest.main()
