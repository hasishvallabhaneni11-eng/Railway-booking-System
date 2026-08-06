"""
main.py — System driver and user-facing interface.

This file coordinates the booking workflow by delegating to:
    • routes.py   – static data
    • fare.py     – fare calculations
    • promo.py    – promotional discounts
    • validators.py – crash-proof input helpers
    • display.py  – formatted output
No mathematical calculations or static data reside here.
"""

from routes import CITIES, TRAIN_TYPES, TRAVEL_CLASSES, get_distance
from fare import compute_passenger_fare, calculate_travel_time, get_free_baggage
from promo import validate_promo, apply_promo
from validators import (
    get_positive_int,
    get_positive_float,
    get_non_empty_string,
    get_yes_no,
)
from display import (
    banner,
    section,
    show_route_table,
    show_city_menu,
    show_train_menu,
    show_class_menu,
    show_journey_summary,
    show_passenger_fare,
    show_final_receipt,
)


# ═══════════════════════════════════════════════════════════════════
# Journey selection
# ═══════════════════════════════════════════════════════════════════
def select_route() -> tuple[str, str, int]:
    """Let the user pick origin and destination; returns
    (origin, destination, distance_km)."""
    section("Select Origin City")
    show_city_menu()
    origin_idx = get_positive_int(
        "  Enter origin city number: ", min_val=1, max_val=len(CITIES)
    ) - 1
    origin = CITIES[origin_idx]

    while True:
        section("Select Destination City")
        show_city_menu()
        dest_idx = get_positive_int(
            "  Enter destination city number: ", min_val=1, max_val=len(CITIES)
        ) - 1
        destination = CITIES[dest_idx]

        if destination == origin:
            print("  [!] Destination cannot be the same as origin. Try again.")
            continue

        distance = get_distance(origin, destination)
        if distance is None:
            print(f"  [!] No direct route between {origin} and {destination}.")
            continue

        return origin, destination, distance


def select_train_type() -> str:
    """Let the user pick a train type; returns the train-type name."""
    section("Select Train Type")
    show_train_menu()
    idx = get_positive_int(
        "  Enter train type number: ", min_val=1, max_val=len(TRAIN_TYPES)
    ) - 1
    return TRAIN_TYPES[idx][0]


def select_travel_class() -> str:
    """Let the user pick a travel class; returns the class name."""
    section("Select Travel Class")
    show_class_menu()
    idx = get_positive_int(
        "  Enter class number: ", min_val=1, max_val=len(TRAVEL_CLASSES)
    ) - 1
    return TRAVEL_CLASSES[idx][0]


# ═══════════════════════════════════════════════════════════════════
# Passenger intake
# ═══════════════════════════════════════════════════════════════════
def collect_passenger_data(
    index: int,
    travel_class: str,
) -> dict:
    """Collect name, age, and baggage weight for one passenger."""
    section(f"Passenger {index} Details")

    name = get_non_empty_string(f"  Name  : ")
    age = get_positive_int(f"  Age   : ", min_val=1, max_val=150)

    free_bag = get_free_baggage(travel_class)
    print(f"  (Free baggage allowance for {travel_class}: {free_bag} kg)")
    baggage = get_positive_float(f"  Baggage weight (kg): ")

    return {"name": name, "age": age, "baggage": baggage}


# ═══════════════════════════════════════════════════════════════════
# Promo-code prompt
# ═══════════════════════════════════════════════════════════════════
def prompt_promo_code(subtotal: float) -> tuple[str | None, str | None, float]:
    """
    Ask whether the user has a promo code.

    Returns (code | None, description | None, final_total).
    """
    section("Promo Code")
    use_promo = get_yes_no("  Do you have a promo code? (y/n): ")

    if not use_promo:
        return None, None, subtotal

    code = get_non_empty_string("  Enter promo code: ")

    if not validate_promo(code):
        print(f"  [!] Invalid promo code '{code}'. Proceeding without discount.")
        return None, None, subtotal

    new_total, desc = apply_promo(code, subtotal)
    print(f"  [OK] Promo '{code.upper()}' applied! {desc}")
    return code.upper(), desc, new_total


# ═══════════════════════════════════════════════════════════════════
# Main booking workflow
# ═══════════════════════════════════════════════════════════════════
def main() -> None:
    """Run the complete interactive booking session."""
    banner("RAILWAY TICKET BOOKING SYSTEM")

    # Show available routes
    show_route_table()

    # 1. Route selection
    origin, destination, distance = select_route()

    # 2. Train type
    train_type = select_train_type()

    # 3. Travel class
    travel_class = select_travel_class()

    # 4. Travel time
    travel_hours = calculate_travel_time(distance, train_type)

    # 5. Number of passengers
    section("Number of Passengers")
    num_passengers = get_positive_int(
        "  How many passengers? ", min_val=1, max_val=50
    )

    # Show journey overview
    show_journey_summary(
        origin, destination, distance,
        train_type, travel_class, travel_hours,
        num_passengers,
    )

    # 6. Collect passenger details & compute fares
    passenger_summaries: list[dict] = []
    subtotal = 0.0

    for i in range(1, num_passengers + 1):
        pdata = collect_passenger_data(i, travel_class)

        breakdown = compute_passenger_fare(
            distance_km=distance,
            age=pdata["age"],
            train_type=train_type,
            travel_class=travel_class,
            baggage_kg=pdata["baggage"],
        )

        show_passenger_fare(
            index=i,
            name=pdata["name"],
            age=pdata["age"],
            baggage_kg=pdata["baggage"],
            breakdown=breakdown,
        )

        passenger_summaries.append({
            "index":   i,
            "name":    pdata["name"],
            "age":     pdata["age"],
            "baggage": pdata["baggage"],
            "fare":    breakdown["total_fare"],
        })
        subtotal += breakdown["total_fare"]

    subtotal = round(subtotal, 2)

    # 7. Promo code
    promo_code, promo_desc, grand_total = prompt_promo_code(subtotal)

    # 8. Final receipt
    show_final_receipt(
        passengers=passenger_summaries,
        subtotal=subtotal,
        promo_code=promo_code,
        promo_desc=promo_desc,
        grand_total=grand_total,
    )


# ═══════════════════════════════════════════════════════════════════
# Entry point
# ═══════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    main()
