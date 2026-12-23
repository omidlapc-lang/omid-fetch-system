"""Local access credentials for opening the application."""

from __future__ import annotations

import hmac
import unicodedata


# The approved operator account. Input is normalised so that the same Persian
# words typed with an Arabic keyboard layout (ي / ك) are accepted as well.
_USERNAME = "امید"
_PASSWORD = "افشین"

_PERSIAN_REPLACEMENTS = str.maketrans({
    "\u064a": "\u06cc",  # Arabic Yeh -> Persian Yeh
    "\u0649": "\u06cc",  # Alef Maksura -> Persian Yeh
    "\u0643": "\u06a9",  # Arabic Kaf -> Persian Keheh
})


def _normalise(value: str) -> str:
    text = unicodedata.normalize("NFC", value.strip())
    return text.translate(_PERSIAN_REPLACEMENTS)


def verify_credentials(username: str, password: str) -> bool:
    """Return True only for the approved username and password."""
    if not isinstance(username, str) or not isinstance(password, str):
        return False
    expected_user = _normalise(_USERNAME).encode("utf-8")
    expected_pass = _normalise(_PASSWORD).encode("utf-8")
    supplied_user = _normalise(username).encode("utf-8")
    supplied_pass = _normalise(password).encode("utf-8")
    return hmac.compare_digest(supplied_user, expected_user) and hmac.compare_digest(
        supplied_pass, expected_pass
    )
