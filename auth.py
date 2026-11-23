"""Food Bus authentication foundations.

This module contains provider-independent helpers only. It does NOT send SMS,
store OTP challenges, create sessions, or authenticate users by itself.
Those operations must be connected to persistent storage and an SMS gateway
before production use.
"""
from __future__ import annotations

import hashlib
import hmac
import secrets
import string
import time
from typing import Any

ROLES = {"customer", "admin", "delivery"}

# Permissions are checked server-side; hiding a page is not authorization.
ROLE_PERMISSIONS = {
    "customer": {"profile:read:self", "orders:create", "orders:read:self"},
    "delivery": {"deliveries:read:assigned", "deliveries:update:assigned"},
    "admin": {
        "customers:read",
        "orders:read:all",
        "orders:assign",
        "orders:update",
        "menu:manage",
        "memberships:manage",
    },
}


class AuthenticationError(ValueError):
    """Raised when an authentication input is invalid."""


class AuthorizationError(PermissionError):
    """Raised when a role lacks the requested permission."""


def normalize_indian_mobile(value: str) -> str:
    """Normalize an Indian mobile number to +91XXXXXXXXXX."""
    digits = "".join(ch for ch in str(value) if ch.isdigit())
    if digits.startswith("91") and len(digits) == 12:
        digits = digits[2:]
    elif len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    if len(digits) != 10 or digits[0] not in "6789":
        raise AuthenticationError("Enter a valid 10-digit Indian mobile number.")
    return "+91" + digits


def generate_otp() -> str:
    """Generate a cryptographically secure six-digit OTP."""
    return f"{secrets.randbelow(1_000_000):06d}"


def hash_otp(phone: str, otp: str, server_secret: str) -> str:
    """Create an HMAC digest; never store the OTP itself."""
    if not (otp.isdigit() and len(otp) == 6):
        raise AuthenticationError("OTP must contain exactly six digits.")
    if len(server_secret) < 32:
        raise AuthenticationError("OTP signing secret is not configured securely.")
    message = f"{normalize_indian_mobile(phone)}:{otp}".encode("utf-8")
    return hmac.new(server_secret.encode("utf-8"), message, hashlib.sha256).hexdigest()


def verify_otp(
    phone: str,
    otp: str,
    stored_digest: str,
    server_secret: str,
    expires_at: float,
    attempts_used: int,
    max_attempts: int = 5,
    now: float | None = None,
) -> bool:
    """Verify an OTP digest, expiry, and attempt limit.

    The caller must persist/increment attempts_used atomically in the database
    and mark the challenge consumed after success.
    """
    current_time = time.time() if now is None else now
    if current_time > expires_at or attempts_used >= max_attempts:
        return False
    try:
        candidate = hash_otp(phone, otp, server_secret)
    except AuthenticationError:
        return False
    return hmac.compare_digest(candidate, stored_digest)


def has_permission(role: str, permission: str) -> bool:
    """Return whether a validated user's role has a permission."""
    return role in ROLE_PERMISSIONS and permission in ROLE_PERMISSIONS[role]


def require_permission(user: dict[str, Any] | None, permission: str) -> None:
    """Raise unless a trusted, server-loaded user has the permission.

    Never trust a role supplied by a form, URL parameter, or browser state.
    Load the role from the database after validating the user's session.
    """
    if not user or user.get("role") not in ROLES:
        raise AuthorizationError("Please log in first.")
    if not has_permission(str(user["role"]), permission):
        raise AuthorizationError("You are not allowed to perform this action.")
