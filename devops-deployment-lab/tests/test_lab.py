import re
import unittest
from pathlib import Path

SOURCE = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")

class DevOpsLabTests(unittest.TestCase):
    def test_arabic_rtl_and_responsive_layout(self):
        self.assertIn('<html lang="ar" dir="rtl">', SOURCE)
        self.assertIn('name="viewport"', SOURCE)
        self.assertIn("@media(max-width:850px)", SOURCE)

    def test_fifteen_learning_units(self):
        start = SOURCE.index("const lessons=[")
        end = SOURCE.index("\n];\nlet current", start)
        titles = re.findall(r'\{title:"([^"]+)"', SOURCE[start:end])
        self.assertEqual(len(titles), 15)
        self.assertIn("المشروع النهائي: نشر تطبيق تعليمي بأمان", titles[-1])

    def test_all_practice_tools_exist(self):
        for tool_id in ("analyzeDocker", "makePipeline", "nextDeploy", "rollback", "checkHealth"):
            self.assertIn(f'id="{tool_id}"', SOURCE)

    def test_back_link_and_progress_storage(self):
        self.assertIn("https://motaalemsmart.wordpress.com/learn-programming/", SOURCE)
        self.assertIn("localStorage.setItem('devops-lab-done'", SOURCE)

    def test_local_only_and_no_secret_collection(self):
        self.assertIn("لا تتصل بخوادم", SOURCE)
        self.assertIn("لا تطلب مفاتيح أو أسرارًا", SOURCE)
        self.assertNotIn("fetch(", SOURCE)
        self.assertNotIn("eval(", SOURCE)

    def test_rollback_is_simulated_only(self):
        self.assertIn("لم يتم الاتصال بأي خادم", SOURCE)
        self.assertIn("محاكاة التراجع", SOURCE)

if __name__ == "__main__":
    unittest.main()
