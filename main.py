#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Worst Pizza Topping -- a one-line pitch for make.fun.

Deterministic and offline: prints exactly one line under 200 characters.
No network, no randomness, no file writes outside stdout.
"""

LINE = (
    "Durian on pizza: the topping so strong it clears the room, "
    "voids the warranty on your nose, and makes the delivery guy "
    "demand hazard pay before ringing the bell."
)


def main() -> None:
    assert len(LINE) < 200, "pitch must stay under 200 characters"
    print(LINE)


if __name__ == "__main__":
    main()
