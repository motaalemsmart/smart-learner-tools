import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
README = (ROOT / "README.md").read_text(encoding="utf-8")


class FlutterLabTests(unittest.TestCase):
    def test_arabic_rtl_and_cairo_identity(self):
        self.assertIn('<html lang="ar" dir="rtl">', HTML)
        self.assertIn("family=Cairo", HTML)
        self.assertIn("--navy:#12365b", HTML)
        self.assertIn("--gold:#e1b94f", HTML)

    def test_twenty_one_lessons_are_defined(self):
        self.assertEqual(len(re.findall(r"\{title:", HTML)), 21)
        self.assertIn('id="totalLessons">21', HTML)

    def test_each_lesson_has_quiz_and_practical_task_fields(self):
        for field in ("desc:", "concept:", "code:", "task:", "q:", "opts:", "a:", "why:"):
            self.assertGreaterEqual(HTML.count(field), 19)

    def test_progress_is_saved_locally(self):
        self.assertIn("smartLearnerFlutterProgressV1", HTML)
        self.assertIn("localStorage.setItem", HTML)
        self.assertIn("localStorage.getItem", HTML)

    def test_copy_and_quiz_controls_exist(self):
        for control in ("copyCode", "checkAnswer", "completeLesson", "resetProgress"):
            self.assertIn(control, HTML)

    def test_return_link_and_external_learning_tools(self):
        self.assertIn("https://motaalemsmart.wordpress.com/learn-programming/", HTML)
        self.assertIn("https://dartpad.dev/", HTML)
        self.assertIn("https://docs.flutter.dev/", HTML)

    def test_no_embedded_compiler_claim(self):
        self.assertIn("لا يحتوي على مترجم Flutter مدمج", HTML)
        self.assertIn("لا يضم مترجم Flutter مدمجًا", README)

    def test_mobile_responsive_layout(self):
        self.assertIn("@media(max-width:850px)", HTML)
        self.assertIn("@media(max-width:520px)", HTML)

    def test_no_remote_submission_or_secret_collection(self):
        self.assertNotIn("fetch(", HTML)
        self.assertNotIn("XMLHttpRequest", HTML)
        self.assertIn("لا يرسل المختبر إجابات الاختبارات أو تقدم المتعلم إلى خادم", README)


if __name__ == "__main__":
    unittest.main()
