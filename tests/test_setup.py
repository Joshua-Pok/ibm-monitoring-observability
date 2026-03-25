import unittest

class TestSetup(unittest.TestCase):
    def test_environment_is_ready(self):
        self.assertEqual(1, 1)

if __name__ == "__main__":
    unittest.main()
