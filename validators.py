"""
validators.py — Input-validation and safe-prompt utilities.

Centralises all user-input handling so that main.py stays clean
and every other module remains free of I/O.
"""


def get_positive_int(prompt: str, *, min_val: int = 1,
                     max_val: int | None = None) -> int:
    """Prompt until the user enters an integer in [min_val, max_val]."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print(f"  [!] Please enter a valid whole number.")
            continue
        if value < min_val:
            print(f"  [!] Value must be at least {min_val}.")
            continue
        if max_val is not None and value > max_val:
            print(f"  [!] Value must be at most {max_val}.")
            continue
        return value


def get_positive_float(prompt: str, *, min_val: float = 0.0,
                       strict_positive: bool = True) -> float:
    """Prompt until the user enters a positive (or non-negative) float."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print(f"  [!] Please enter a valid number.")
            continue
        if strict_positive and value <= 0:
            print(f"  [!] Value must be greater than zero.")
            continue
        if not strict_positive and value < min_val:
            print(f"  [!] Value must be at least {min_val}.")
            continue
        return value


def get_menu_choice(prompt: str, options: list[str]) -> int:
    """
    Display a numbered menu of *options*, prompt, and return the
    **0-based index** of the user's choice.
    """
    for idx, option in enumerate(options, start=1):
        print(f"  {idx}. {option}")
    return get_positive_int(prompt, min_val=1, max_val=len(options)) - 1


def get_non_empty_string(prompt: str) -> str:
    """Prompt until the user enters a non-blank string."""
    while True:
        raw = input(prompt).strip()
        if raw:
            return raw
        print("  [!] Input cannot be empty.")


def get_yes_no(prompt: str) -> bool:
    """Prompt until the user enters y/yes or n/no (case-insensitive).
    Returns True for yes, False for no."""
    while True:
        raw = input(prompt).strip().lower()
        if raw in ("y", "yes"):
            return True
        if raw in ("n", "no"):
            return False
        print("  [!] Please enter 'y' or 'n'.")
