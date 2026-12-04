import unittest
from core import grade_headers

class TestHeadersGrader(unittest.TestCase):
    def test_grades(self):
        perfect = grade_headers({"Strict-Transport-Security": "1", "Content-Security-Policy": "default-src 'self'", "X-Content-Type-Options": "nosniff", "X-Frame-Options": "DENY", "Referrer-Policy": "no-referrer"})
        self.assertEqual(perfect["grade"], "A+")
        bad = grade_headers({"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Credentials": "true"})
        self.assertEqual(bad["grade"], "F")

if __name__ == "__main__":
    unittest.main()
