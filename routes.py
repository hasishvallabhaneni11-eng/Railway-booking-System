"""
routes.py — Static route data and distance-lookup utilities.

All bidirectional routes and their distances (in km) are defined here.
No computation or I/O logic belongs in this module.
"""

# ────────────────────────────────────────────────────────────────────
# City constants (canonical names used throughout the system)
# ────────────────────────────────────────────────────────────────────
CITIES = ["New Delhi", "Mumbai", "Kolkata", "Chennai", "Hyderabad"]

# ────────────────────────────────────────────────────────────────────
# Route table — stored as {frozenset({city_a, city_b}): distance_km}
# Using frozenset makes lookups bidirectional by default.
# ────────────────────────────────────────────────────────────────────
_ROUTE_TABLE: dict[frozenset[str], int] = {
    frozenset({"New Delhi", "Mumbai"}):    1_460,
    frozenset({"New Delhi", "Kolkata"}):   1_525,
    frozenset({"New Delhi", "Chennai"}):   2_200,
    frozenset({"New Delhi", "Hyderabad"}): 1_670,
    frozenset({"Mumbai", "Kolkata"}):      1_970,
    frozenset({"Mumbai", "Chennai"}):      1_300,
    frozenset({"Mumbai", "Hyderabad"}):      711,
    frozenset({"Kolkata", "Chennai"}):     1_200,
    frozenset({"Kolkata", "Hyderabad"}):   1_600,
    frozenset({"Chennai", "Hyderabad"}):     633,
}

# ────────────────────────────────────────────────────────────────────
# Train-type definitions: (label, average_speed_kmph)
# ────────────────────────────────────────────────────────────────────
TRAIN_TYPES = [
    ("Superfast", 120),
    ("Express",   110),
    ("Fast Passenger", 90),
]

# ────────────────────────────────────────────────────────────────────
# Travel-class definitions: (label, fare_multiplier, free_baggage_kg)
# ────────────────────────────────────────────────────────────────────
TRAVEL_CLASSES = [
    ("Sleeper",    1.0, 20),
    ("AC 3-Tier",  1.5, 30),
    ("AC 2-Tier",  2.0, 40),
]


# ────────────────────────────────────────────────────────────────────
# Public helpers
# ────────────────────────────────────────────────────────────────────
def get_distance(city_a: str, city_b: str) -> int | None:
    """Return the distance (km) between two cities, or None if
    the route does not exist (including same-city lookups)."""
    if city_a == city_b:
        return None
    return _ROUTE_TABLE.get(frozenset({city_a, city_b}))


def get_all_routes() -> list[tuple[str, str, int]]:
    """Return a sorted list of (city_a, city_b, distance_km) tuples
    for display purposes."""
    routes = []
    for pair, dist in _ROUTE_TABLE.items():
        cities_sorted = sorted(pair)
        routes.append((cities_sorted[0], cities_sorted[1], dist))
    routes.sort(key=lambda r: (r[0], r[1]))
    return routes
