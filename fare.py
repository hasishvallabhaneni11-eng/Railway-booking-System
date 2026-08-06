"""
fare.py — All mathematical / fare-calculation logic.

Implements the 6-step fare pipeline and promo-code discounts.
This module is pure computation — no I/O (print / input) calls.
"""

from routes import TRAIN_TYPES, TRAVEL_CLASSES


# ═══════════════════════════════════════════════════════════════════
# Step 1 — Distance-based slab fare
# ═══════════════════════════════════════════════════════════════════
def calculate_slab_fare(distance_km: int) -> float:
    """
    Base fare = INR 100 (flat)
    + first 100 km   → INR 1.00 / km
    + next  200 km   → INR 0.80 / km   (101–300 km)
    + beyond 300 km  → INR 0.60 / km
    """
    fare = 100.0  # flat base

    if distance_km <= 100:
        fare += distance_km * 1.00
    elif distance_km <= 300:
        fare += 100 * 1.00
        fare += (distance_km - 100) * 0.80
    else:
        fare += 100 * 1.00
        fare += 200 * 0.80
        fare += (distance_km - 300) * 0.60
    return fare


# ═══════════════════════════════════════════════════════════════════
# Step 2 — Senior-citizen discount
# ═══════════════════════════════════════════════════════════════════
def apply_senior_discount(fare: float, age: int) -> float:
    """40 % discount if age is strictly > 60."""
    if age > 60:
        fare *= 0.60
    return fare


# ═══════════════════════════════════════════════════════════════════
# Step 3 — Train premium
# ═══════════════════════════════════════════════════════════════════
_TRAIN_PREMIUM = {
    "Fast Passenger": 1.00,
    "Express":        1.25,
    "Superfast":      1.50,
}


def apply_train_premium(fare: float, train_type: str) -> float:
    """Multiply by the train-type premium factor."""
    return fare * _TRAIN_PREMIUM[train_type]


# ═══════════════════════════════════════════════════════════════════
# Step 4 — Class premium
# ═══════════════════════════════════════════════════════════════════
_CLASS_MULTIPLIER = {name: mult for name, mult, _ in TRAVEL_CLASSES}


def apply_class_premium(fare: float, travel_class: str) -> float:
    """Multiply by the travel-class fare multiplier."""
    return fare * _CLASS_MULTIPLIER[travel_class]


# ═══════════════════════════════════════════════════════════════════
# Step 5 — Excess-baggage fee
# ═══════════════════════════════════════════════════════════════════
_FREE_BAGGAGE = {name: allowance for name, _, allowance in TRAVEL_CLASSES}


def calculate_baggage_fee(baggage_kg: float, travel_class: str) -> float:
    """INR 15 per kg over the free allowance for the chosen class."""
    free = _FREE_BAGGAGE[travel_class]
    excess = baggage_kg - free
    if excess > 0:
        return excess * 15.0
    return 0.0


def get_free_baggage(travel_class: str) -> int:
    """Return the free baggage allowance (kg) for a travel class."""
    return _FREE_BAGGAGE[travel_class]


# ═══════════════════════════════════════════════════════════════════
# Step 6 — Flat surcharge
# ═══════════════════════════════════════════════════════════════════
_FLAT_SURCHARGE = {
    "Superfast":      100.0,
    "Express":         50.0,
    "Fast Passenger":   0.0,
}


def apply_flat_surcharge(fare: float, train_type: str) -> float:
    """Add the per-passenger flat surcharge based on train type."""
    return fare + _FLAT_SURCHARGE[train_type]


# ═══════════════════════════════════════════════════════════════════
# Full per-passenger pipeline
# ═══════════════════════════════════════════════════════════════════
def compute_passenger_fare(
    distance_km: int,
    age: int,
    train_type: str,
    travel_class: str,
    baggage_kg: float,
) -> dict:
    """
    Run Steps 1–6 and return a breakdown dict:
        {
            "slab_fare", "after_senior", "after_train_premium",
            "after_class_premium", "baggage_fee", "surcharge",
            "total_fare", "is_senior"
        }
    """
    step1 = calculate_slab_fare(distance_km)
    step2 = apply_senior_discount(step1, age)
    step3 = apply_train_premium(step2, train_type)
    step4 = apply_class_premium(step3, travel_class)
    bag_fee = calculate_baggage_fee(baggage_kg, travel_class)
    step5 = step4 + bag_fee
    total = apply_flat_surcharge(step5, train_type)

    return {
        "slab_fare":           round(step1, 2),
        "after_senior":        round(step2, 2),
        "after_train_premium": round(step3, 2),
        "after_class_premium": round(step4, 2),
        "baggage_fee":         round(bag_fee, 2),
        "surcharge":           round(_FLAT_SURCHARGE[train_type], 2),
        "total_fare":          round(total, 2),
        "is_senior":           age > 60,
    }


# ═══════════════════════════════════════════════════════════════════
# Travel-time helper
# ═══════════════════════════════════════════════════════════════════
_TRAIN_SPEED = {name: speed for name, speed in TRAIN_TYPES}


def calculate_travel_time(distance_km: int, train_type: str) -> float:
    """Return travel time in hours (Distance ÷ Speed)."""
    return distance_km / _TRAIN_SPEED[train_type]


def format_travel_time(hours: float) -> str:
    """Convert decimal hours to a human-readable 'Xh Ym' string."""
    h = int(hours)
    m = int(round((hours - h) * 60))
    return f"{h}h {m}m"
