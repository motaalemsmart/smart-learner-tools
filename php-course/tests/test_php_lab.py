import re
import unittest
from pathlib import Path

HTML = Path(__file__).resolve().parents[1] / "index.html"
SOURCE = HTML.read_text(encoding="utf-8")

def lesson_array():
    start = SOURCE.index("const lessons = [")
    end = SOURCE.index("\n];\nlet php", start)
    return SOURCE[start:end]

class PhpLabStructureTests(unittest.TestCase):
    def test_arabic_rtl_and_mobile_viewport(self):
        self.assertIn('<html lang="ar" dir="rtl">', SOURCE)
        self.assertIn('name="viewport"', SOURCE)
        self.assertIn("@media(max-width:850px)", SOURCE)

    def test_all_19_lessons_are_present(self):
        titles = re.findall(r'\{title:"([^"]+)"', lesson_array())
        self.assertEqual(len(titles), 19)
        self.assertIn("المشروع النهائي: سجل ملاحظات", titles[-1])

    def test_project_shortcut_opens_final_lesson(self):
        self.assertIn("$('project').onclick=()=>show(lessons.length-1);", SOURCE)

    def test_php_runtime_uses_stream_execution(self):
        self.assertIn("php.runStream({scriptPath:'/index.php'})", SOURCE)
        self.assertIn("await response.stdoutText", SOURCE)
        self.assertIn("await response.stderrText", SOURCE)

    def test_back_link_returns_to_programming_paths(self):
        self.assertIn(
            'href="https://motaalemsmart.wordpress.com/learn-programming/"',
            SOURCE,
        )

    def test_progress_is_saved_locally(self):
        self.assertIn("localStorage.setItem('php-lab-done'", SOURCE)
        self.assertIn("localStorage.getItem('php-lab-done'", SOURCE)

if __name__ == "__main__":
    unittest.main()
