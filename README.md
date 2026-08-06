# 🚂 Railway Ticket Booking System

An interactive, modular command-line Railway Ticket Booking System built in Python.

## Project Structure

```
railway_booking/
├── main.py          # System driver & user-facing interface (no math / data)
├── routes.py        # Static route, train-type & travel-class definitions
├── fare.py          # 6-step fare calculation pipeline (pure computation)
├── promo.py         # Promotional code validation & application
├── validators.py    # Crash-proof input-validation utilities
├── display.py       # Formatted output (banners, tables, receipts)
└── README.md        # This file
```

## How to Run

### Prerequisites
- **Python 3.10+** (uses `X | Y` union type hints)

### Steps

```bash
cd railway_booking
python main.py
```

The program is fully interactive — follow the on-screen prompts to:
1. Select an origin and destination city
2. Choose a train type (Superfast / Express / Fast Passenger)
3. Choose a travel class (Sleeper / AC 3-Tier / AC 2-Tier)
4. Enter the number of passengers
5. Provide each passenger's name, age, and baggage weight
6. Optionally apply a promo code (`ADG20` or `WINTER500`)
7. View the complete booking receipt

## Available Routes

| Route                    | Distance  |
|--------------------------|-----------|
| New Delhi ↔ Mumbai       | 1,460 km  |
| New Delhi ↔ Kolkata      | 1,525 km  |
| New Delhi ↔ Chennai      | 2,200 km  |
| New Delhi ↔ Hyderabad    | 1,670 km  |
| Mumbai ↔ Kolkata         | 1,970 km  |
| Mumbai ↔ Chennai         | 1,300 km  |
| Mumbai ↔ Hyderabad       | 711 km    |
| Kolkata ↔ Chennai        | 1,200 km  |
| Kolkata ↔ Hyderabad      | 1,600 km  |
| Chennai ↔ Hyderabad      | 633 km    |

## Fare Calculation (6 Steps)

1. **Slab Fare** — ₹100 base + distance-based slab rates
2. **Senior Citizen Discount** — 40% off if age > 60
3. **Train Premium** — Multiplier based on train type
4. **Class Premium** — Multiplier based on travel class
5. **Excess Baggage Fee** — ₹15/kg over free allowance
6. **Flat Surcharge** — Per-passenger surcharge by train type

## Promo Codes

| Code       | Discount                              |
|------------|---------------------------------------|
| `ADG20`    | 20% off the subtotal                  |
| `WINTER500`| ₹500 off the subtotal (minimum ₹0)   |

## Error Handling

The system is crash-proof and handles:
- Invalid string inputs where numbers are expected
- Out-of-range menu selections
- Negative or zero baggage weight
- Same origin and destination
- Invalid promo codes

## Design Principles

- **Separation of Concerns** — `main.py` is purely a coordinator
- **No hardcoded data in logic** — All static data lives in `routes.py`
- **Pure computation** — `fare.py` has no I/O side effects
- **Crash-proof inputs** — `validators.py` loops until valid input is received
