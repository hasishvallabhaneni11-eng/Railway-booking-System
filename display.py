"""
display.py -- Formatted output / presentation utilities.

Handles all visual formatting (banners, tables, receipts) so that
main.py only orchestrates flow, and fare.py stays pure computation.
"""

from routes import CITIES, get_all_routes, TRAIN_TYPES, TRAVEL_CLASSES
from fare import format_travel_time


# ================================================================
# Decorative helpers
# ================================================================
LINE_WIDTH = 60
THIN_LINE  = "-" * LINE_WIDTH
THICK_LINE = "=" * LINE_WIDTH


def banner(title: str) -> None:
    """Print a centred title between thick lines."""
    print()
    print(THICK_LINE)
    print(title.center(LINE_WIDTH))
    print(THICK_LINE)


def section(title: str) -> None:
    """Print a section heading between thin lines."""
    print()
    print(THIN_LINE)
    print(f"  {title}")
    print(THIN_LINE)


# ================================================================
# Route table
# ================================================================
def show_route_table() -> None:
    """Print all available routes with distances."""
    section("Available Routes")
    print(f"  {'Route':<35} {'Distance':>10}")
    print(f"  {'-' * 35} {'-' * 10}")
    for city_a, city_b, dist in get_all_routes():
        label = f"{city_a} <-> {city_b}"
        print(f"  {label:<35} {dist:>7,} km")


# ================================================================
# City selector
# ================================================================
def show_city_menu() -> None:
    """Print the numbered list of cities."""
    for idx, city in enumerate(CITIES, start=1):
        print(f"  {idx}. {city}")


# ================================================================
# Train & class selectors
# ================================================================
def show_train_menu() -> None:
    """Print train types with speeds."""
    for idx, (name, speed) in enumerate(TRAIN_TYPES, start=1):
        print(f"  {idx}. {name:<20} (Avg. {speed} km/hr)")


def show_class_menu() -> None:
    """Print travel classes with multipliers and baggage allowances."""
    for idx, (name, mult, bag) in enumerate(TRAVEL_CLASSES, start=1):
        print(f"  {idx}. {name:<12}  Fare: {mult:.1f}x  |  "
              f"Free baggage: {bag} kg")


# ================================================================
# Journey summary (pre-passenger)
# ================================================================
def show_journey_summary(
    origin: str,
    destination: str,
    distance: int,
    train_type: str,
    travel_class: str,
    travel_hours: float,
    num_passengers: int,
) -> None:
    """Print a compact overview of the chosen journey."""
    section("Journey Summary")
    print(f"  Route         : {origin} -> {destination}")
    print(f"  Distance      : {distance:,} km")
    print(f"  Train type    : {train_type}")
    print(f"  Travel class  : {travel_class}")
    print(f"  Travel time   : {format_travel_time(travel_hours)}")
    print(f"  Passengers    : {num_passengers}")


# ================================================================
# Per-passenger fare breakdown
# ================================================================
def show_passenger_fare(
    index: int,
    name: str,
    age: int,
    baggage_kg: float,
    breakdown: dict,
) -> None:
    """Print the fare breakdown for one passenger."""
    section(f"Fare Breakdown - Passenger {index}: {name}")
    print(f"  Age             : {age} {'(Senior Citizen)' if breakdown['is_senior'] else ''}")
    print(f"  Baggage         : {baggage_kg} kg")
    print()
    print(f"  Step 1 - Slab fare          : INR {breakdown['slab_fare']:>10,.2f}")

    if breakdown["is_senior"]:
        print(f"  Step 2 - Senior discount    : INR {breakdown['after_senior']:>10,.2f}  (40% off)")
    else:
        print(f"  Step 2 - Senior discount    : INR {breakdown['after_senior']:>10,.2f}  (N/A)")

    print(f"  Step 3 - Train premium      : INR {breakdown['after_train_premium']:>10,.2f}")
    print(f"  Step 4 - Class premium      : INR {breakdown['after_class_premium']:>10,.2f}")
    print(f"  Step 5 - Baggage fee        : INR {breakdown['baggage_fee']:>10,.2f}")
    print(f"  Step 6 - Flat surcharge     : INR {breakdown['surcharge']:>10,.2f}")
    print(f"  {'-' * 46}")
    print(f"  Passenger total             : INR {breakdown['total_fare']:>10,.2f}")


# ================================================================
# Final booking receipt
# ================================================================
def show_final_receipt(
    passengers: list[dict],
    subtotal: float,
    promo_code: str | None,
    promo_desc: str | None,
    grand_total: float,
) -> None:
    """Print the grand-total receipt after promo application."""
    banner("BOOKING RECEIPT")
    print()

    # Passenger summary table
    print(f"  {'#':<4} {'Name':<20} {'Age':>4} {'Baggage':>10} {'Fare':>12}")
    print(f"  {'-' * 4} {'-' * 20} {'-' * 4} {'-' * 10} {'-' * 12}")
    for p in passengers:
        print(f"  {p['index']:<4} {p['name']:<20} {p['age']:>4} "
              f"{p['baggage']:>8.1f} kg  INR {p['fare']:>10,.2f}")

    print()
    print(f"  {'Subtotal':<36} : INR {subtotal:>10,.2f}")

    if promo_code:
        print(f"  Promo ({promo_code}): {promo_desc}")

    print(f"  {'-' * 50}")
    print(f"  {'GRAND TOTAL':<36} : INR {grand_total:>10,.2f}")
    print()
    print(THICK_LINE)
    print("  Thank you for booking with Indian Railways!".center(LINE_WIDTH))
    print(THICK_LINE)
    print()
