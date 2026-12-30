
import unittest
import hashlib
from unittest.mock import patch, Mock

from pwned_check import check_pwned_password


class TestPwned(unittest.TestCase):

    @patch("pwned_check.requests.get")
    def test_breached_password(self, mock_get):

        password = "password"

        full_hash = hashlib.sha1(
            password.encode()
        ).hexdigest().upper()

        suffix = full_hash[5:]

        mock_response = Mock()
        mock_response.text = suffix + ":25"
        mock_response.raise_for_status.return_value = None

        mock_get.return_value = mock_response

        result = check_pwned_password(password)

        self.assertEqual(result, 25)

        # Verify that only the prefix was sent
        url = mock_get.call_args[0][0]
        self.assertEqual(url.split("/")[-1], full_hash[:5])

    @patch("pwned_check.requests.get")
    def test_not_breached(self, mock_get):

        mock_response = Mock()
        mock_response.text = ""
        mock_response.raise_for_status.return_value = None

        mock_get.return_value = mock_response

        result = check_pwned_password("UniqueTestPassword123!")

        self.assertEqual(result, 0)

    @patch("pwned_check.requests.get")
    def test_network_error(self, mock_get):

        import requests

        mock_get.side_effect = requests.exceptions.ConnectionError

        result = check_pwned_password("TestPassword123!")

        self.assertIsNone(result)

    @patch("pwned_check.requests.get")
    def test_timeout(self, mock_get):

        import requests

        mock_get.side_effect = requests.exceptions.Timeout

        result = check_pwned_password("TestPassword123!")

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
