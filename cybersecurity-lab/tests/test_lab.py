import re
import unittest
from pathlib import Path

SOURCE = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")

class CybersecurityLabTests(unittest.TestCase):
    def test_arabic_rtl_responsive_and_back_link(self):
        self.assertIn('<html lang="ar" dir="rtl">', SOURCE)
        self.assertIn('name="viewport"', SOURCE)
        self.assertIn("@media(max-width:850px)", SOURCE)
        self.assertIn("https://motaalemsmart.wordpress.com/learn-programming/", SOURCE)

    def test_fifteen_defensive_lessons(self):
        start = SOURCE.index("const lessons=[")
        end = SOURCE.index("\n];\nlet current", start)
        titles = re.findall(r'\{title:"([^"]+)"', SOURCE[start:end])
        self.assertEqual(len(titles), 15)
        self.assertIn("المشروع النهائي: قائمة تأمين تطبيق الدورات", titles[-1])

    def test_all_local_training_tools_exist(self):
        for tool_id in ("checkPassword", "validateInput", "checkHeaders", "makeRisk"):
            self.assertIn(f'id="{tool_id}"', SOURCE)

    def test_password_warning_and_local_progress(self):
        self.assertIn("لا تكتب كلمة مرورك الحقيقية هنا", SOURCE)
        self.assertIn("localStorage.setItem('cyber-lab-done'", SOURCE)
        self.assertIn("لا تتصل بأي موقع", SOURCE)

    def test_trusted_learning_reference(self):
        self.assertIn("https://owasp.org/www-project-top-ten/", SOURCE)

if __name__ == "__main__":
    unittest.main()
