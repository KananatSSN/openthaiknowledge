"""Q23: what is right about blood pressure and speed? Blood runs slower in the
arterioles than in the arteries (ข). Pressure only falls along the way, and speed
picks up again from venule to vein.

The generator shows three curves along the vessels - pressure, speed and total
cross-section - and asks which is which."""

from otk.sets._support.physiology_diagrams import FLOW_QUANTITIES

# Typical values: artery, arteriole, capillary, venule, vein.
PRESSURE = (95, 60, 25, 14, 6)                 # mmHg
AREA = (20, 400, 4500, 4000, 300)              # cm2, all vessels of the kind together
OUTPUT = 83                                    # cm3 of blood per second
SPEED = tuple(OUTPUT / a for a in AREA)        # the same flow through every stage


def solve(ask=("pressure", "velocity"), parts=("pressure", "velocity", "area")):
    return tuple("ABC"[parts.index(quantity)] for quantity in ask)


def check(ask=("pressure", "velocity"), parts=("pressure", "velocity", "area")):
    """Know each curve by its shape: always falling, dipping, or humped."""
    def shape(values):
        if all(a > b for a, b in zip(values, values[1:])):
            return "falls"
        return "dips" if min(values) < min(values[0], values[-1]) else "humps"
    drawn = {"pressure": "falls", "velocity": "dips", "area": "humps"}
    data = dict(zip(FLOW_QUANTITIES, (PRESSURE, SPEED, AREA)))
    letters = {drawn[part]: letter for part, letter in zip(parts, "ABC")}
    return tuple(letters[shape(data[quantity])] for quantity in ask)


PARAMS = {"ask": ("pressure", "velocity"), "parts": ("pressure", "velocity", "area")}
VARIANTS = [{"ask": ("velocity", "area"), "parts": ("area", "pressure", "velocity")},
            {"ask": ("area", "pressure"), "parts": ("velocity", "area", "pressure")},
            {"ask": ("pressure", "velocity"), "parts": ("velocity", "pressure", "area")}]
ANSWER = solve(**PARAMS)
