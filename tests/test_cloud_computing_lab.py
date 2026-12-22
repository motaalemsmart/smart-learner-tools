import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML = (ROOT / "cloud-computing-course" / "index.html").read_text(encoding="utf-8")
README = (ROOT / "cloud-computing-course" / "README.md").read_text(encoding="utf-8")

class CloudComputingLabTests(unittest.TestCase):
    def test_arabic_rtl_cairo_and_back_link(self):
        self.assertIn('<html lang="ar" dir="rtl">', HTML)
        self.assertIn('family=Cairo', HTML)
        self.assertIn('https://motaalemsmart.wordpress.com/learn-programming/', HTML)

    def test_twenty_lessons_and_required_fields(self):
        block = HTML.split("const lessons=[", 1)[1].split("\n];", 1)[0]
        self.assertEqual(len(re.findall(r'\{t:', block)), 20)
        for field in ["d:", "p:", "x:", "q:", "o:", "a:", "e:"]:
            self.assertEqual(len(re.findall(r'\\b' + re.escape(field), block)), 20)
        self.assertIn("20 درسًا", HTML)

    def test_four_interactive_tools_exist(self):
        for item in ["costBtn", "availabilityBtn", "subnetBtn", "responsibilityBtn"]:
            self.assertIn(item, HTML)

    def test_local_progress_is_saved(self):
        self.assertIn("smartLearnerCloudProgressV1", HTML)
        self.assertIn("localStorage.setItem", HTML)

    def test_cloud_topics_are_covered(self):
        for item in ["IaaS", "PaaS", "SaaS", "IAM", "CIDR", "Kubernetes", "Serverless", "RPO", "RTO", "CI/CD"]:
            self.assertIn(item, HTML)

    def test_no_live_cloud_provisioning_or_real_pricing_claim(self):
        for item in ["لا ينشئ موارد فعلية", "ليست عروض أسعار", "AWS", "Azure", "Google Cloud"]:
            self.assertIn(item, HTML + README)

if __name__ == "__main__":
    unittest.main()
