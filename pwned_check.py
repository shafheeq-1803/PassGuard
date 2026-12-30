
import hashlib
import requests


def check_pwned_password(password):
    try:
        # Convert password into SHA-1 hash
        sha1_hash = hashlib.sha1(
            password.encode("utf-8")
        ).hexdigest().upper()

        # Split hash into prefix and suffix
        prefix = sha1_hash[:5]
        suffix = sha1_hash[5:]

        # Send only the first 5 characters
        url = f"https://api.pwnedpasswords.com/range/{prefix}"

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Check returned hash suffixes
        for line in response.text.splitlines():
            returned_suffix, count = line.split(":")

            if returned_suffix == suffix:
                return int(count)

        return 0

    except requests.exceptions.Timeout:
        print("Connection timed out. Try again.")
        return None

    except requests.exceptions.RequestException:
        print("Network error. Check your internet.")
        return None

    except Exception:
        print("Something went wrong. Try again.")
        return None
