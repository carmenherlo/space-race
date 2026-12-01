"""The "Desarrollo" area: the test pages (static/pruebas/), only with a password.

The password comes from the env var SPACE_RACE_DEV_PASSWORD (never in the repo). Typing it
right sets a cookie holding a token derived from it, so changing the password closes every
open session. Without a password set, the area is closed for everyone.
"""

import hashlib
import hmac

COOKIE = "space_race_dev"
AREA = "/pruebas"  # the URL path the cookie opens


def token_for(password: str) -> str:
    """What the cookie holds: not the password itself."""
    return hmac.new(password.encode(), b"space-race-dev", hashlib.sha256).hexdigest()


def is_open(password: str | None, cookie: str | None) -> bool:
    return bool(password and cookie) and hmac.compare_digest(cookie, token_for(password))


def password_ok(password: str | None, typed: str) -> bool:
    return bool(password) and hmac.compare_digest(typed.encode(), password.encode())
