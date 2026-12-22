import re
import unittest
from pathlib import Path

SOURCE = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")

class SoftwareTestingLabTests(unittest.TestCase):
    def test_arabic_rtl_and_responsive_layout(self):
        self.assertIn('<html lang="ar" dir="rtl">', SOURCE)
        self.assertIn('name="viewport"', SOURCE)
        self.assertIn("@media(max-width:850px)", SOURCE)

    def test_fifteen_learning_units(self):
        start = SOURCE.index("const lessons=[")
        end = SOURCE.index("\n];\nlet current", start)
        titles = re.findall(r'\{title:"([^"]+)"', SOURCE[start:end])
        self.assertEqual(len(titles), 15)
        self.assertIn("المشروع النهائي: خطة اختبار تطبيق إدارة الدورات", titles[-1])

    def test_required_practice_tools_exist(self):
        for tool_id in ("addCase", "makeBug", "checkBounds", "runTests"):
            self.assertIn(f'id="{tool_id}"', SOURCE)

    def test_input_validation_and_safe_local_execution(self):
        self.assertIn("!!priceRaw&&!!discountRaw", SOURCE)
        self.assertIn("!minRaw||!maxRaw", SOURCE)
        self.assertIn("Array.isArray(parsed)", SOURCE)
        self.assertNotIn("eval(", SOURCE)
        self.assertNotIn("fetch(", SOURCE)

    def test_local_progress_and_back_link(self):
        self.assertIn("localStorage.setItem('qa-lab-done'", SOURCE)
        self.assertIn("https://motaalemsmart.wordpress.com/learn-programming/", SOURCE)
        self.assertIn("https://motaalemsmart.wordpress.com/courses/software-testing-quality-assurance-for-developers/", SOURCE)

if __name__ == "__main__":
    unittest.main()
