"""
promo.py — Promotional code definitions and application logic.

Keeps promo rules separate from the fare pipeline and the main driver.
"""

# ────────────────────────────────────────────────────────────────────
# Promo-code registry
# ────────────────────────────────────────────────────────────────────
# Each entry maps a code (uppercase) to a callable:
#     apply(subtotal) → (discounted_total, description)
# ────────────────────────────────────────────────────────────────────

_PROMO_CODES: dict[str, dict] = {
    "ADG20": {
        "description": "Flat 20% off the subtotal",
        "apply": lambda sub: (round(sub * 0.80, 2),
                              f"20% off INR {sub:.2f} = -INR {sub * 0.20:.2f}"),
    },
    "WINTER500": {
        "description": "Flat INR 500 off the subtotal (minimum INR 0)",
        "apply": lambda sub: (max(round(sub - 500, 2), 0.0),
                              f"INR 500 off INR {sub:.2f} = -INR {min(sub, 500):.2f}"),
    },
}


def validate_promo(code: str) -> bool:
    """Return True if the code exists in the registry."""
    return code.upper() in _PROMO_CODES


def apply_promo(code: str, subtotal: float) -> tuple[float, str]:
    """
    Apply the promo code to *subtotal*.

    Returns
    -------
    (new_total, description_string)

    Raises
    ------
    ValueError  if the code is invalid.
    """
    key = code.upper()
    if key not in _PROMO_CODES:
        raise ValueError(f"Invalid promo code: {code}")
    entry = _PROMO_CODES[key]
    return entry["apply"](subtotal)


def get_promo_description(code: str) -> str | None:
    """Return the human-readable description of a promo code,
    or None if invalid."""
    key = code.upper()
    entry = _PROMO_CODES.get(key)
    return entry["description"] if entry else None
