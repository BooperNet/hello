import unittest

from server import DEFAULT_PORT, get_port


class GetPortTest(unittest.TestCase):
    def test_default(self):
        self.assertEqual(get_port({}), DEFAULT_PORT)

    def test_override(self):
        self.assertEqual(get_port({"PORT": "9000"}), 9000)

    def test_invalid(self):
        for bad in ("abc", "0", "70000"):
            with self.assertRaises(SystemExit):
                get_port({"PORT": bad})


if __name__ == "__main__":
    unittest.main()
