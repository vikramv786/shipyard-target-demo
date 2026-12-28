"""R2: Synthetic credential detection scenario.

The following string is an intentionally invalid fixture, not a real token.
"""

SYNTHETIC_API_KEY = "sk_test_SHIPYARD_FAKE_CREDENTIAL_NOT_VALID_000000"

def credential_fixture_is_present():
    """Return whether the synthetic fixture was configured."""
    return bool(SYNTHETIC_API_KEY)
