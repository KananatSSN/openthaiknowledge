"""Q41: which channels are open at the peak of an action potential? Potassium channels
have opened and sodium channels have shut, so the potential turns down again (ข).

Paper problem: ข also has the sodium-potassium pump shut, but the pump never stops; no
option is right in every column, and ข is recorded as the intended one. The generator
leaves the pump out and asks for a numbered point on the curve."""

POINT = {"resting": "rest", "sodium enters": "rising", "potassium leaves": "falling",
         "potassium lingers": "undershoot"}
SODIUM, POTASSIUM, REST = 60, -90, -70          # equilibrium and resting potentials, mV
# case: relative openness of sodium and potassium channels, leak included
OPEN = {"resting": (0.154, 1), "sodium enters": (20, 1), "potassium leaves": (0.1, 10),
        "potassium lingers": (0.1, 4)}
VOLTS = {"rest": -70, "rising": -10, "falling": -20, "undershoot": -84}


def solve(case="potassium leaves", parts=("rest", "rising", "falling", "undershoot")):
    return parts.index(POINT[case]) + 1


def check(case="potassium leaves", parts=("rest", "rising", "falling", "undershoot")):
    """Find where the open channels are pulling the potential, and compare each point."""
    sodium, potassium = OPEN[case]
    target = (SODIUM * sodium + POTASSIUM * potassium) / (sodium + potassium)
    if case == "potassium lingers":             # settled near the target, below rest
        found = [p for p in parts if VOLTS[p] < REST and abs(VOLTS[p] - target) < 5]
    elif abs(target - REST) < 1:
        found = [p for p in parts if VOLTS[p] == REST]
    else:                                       # between rest and the peak, on the move
        found = [p for p in parts if VOLTS[p] > REST
                 and (target > VOLTS[p]) == (p == "rising") and (target > 0) == (p == "rising")]
    return parts.index(found[0]) + 1 if len(found) == 1 else None


PARAMS = {"case": "potassium leaves", "parts": ("rest", "rising", "falling", "undershoot")}
VARIANTS = [{"case": c, "parts": ("falling", "undershoot", "rest", "rising")}
            for c in POINT if c != "potassium leaves"]
ANSWER = solve(**PARAMS)
