import unittest
from unittest.mock import patch
import io
import sys
from ..backend import main


class TestBackend(unittest.TestCase):
    @patch("sys.stdin", io.StringIO("1+1\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_calculate_stdin(self, stdout):
        main()

        output = stdout.getvalue().strip()

        self.assertEqual(output, "2.0")


if __name__ == "__main__":
    unittest.main()
