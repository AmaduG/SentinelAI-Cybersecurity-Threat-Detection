
import unittest
from sentinel import analyze_log


class TestSentinelAI(unittest.TestCase):

    def test_failed_login(self):
        result = analyze_log("Failed login attempt")
        self.assertIn("Failed Login", result)

    def test_unauthorized_access(self):
        result = analyze_log("Unauthorized access detected")
        self.assertIn("Unauthorized Access", result)

    def test_sql_injection(self):
        result = analyze_log("SELECT * FROM users")
        self.assertIn("SQL Injection Attempt", result)

    def test_normal_activity(self):
        result = analyze_log("User successfully logged in")
        self.assertEqual(result, [])

    def test_suspicious_ip(self):
        result = analyze_log("Connection from 192.168.1.999")
        self.assertIn("Suspicious IP Activity", result)


if __name__ == "__main__":
    unittest.main()
