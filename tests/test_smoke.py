import unittest

import sandbox_pkg


class SmokeTest(unittest.TestCase):
    def test_package_imports(self):
        self.assertTrue(sandbox_pkg.__doc__)


if __name__ == "__main__":
    unittest.main()
# touched
