"""Q80: an orange-leaved croton moves from open sun to shade. Which comparison is right?
Carotenoids per leaf area are higher in the sun (ข).

Paper problem: ก, more chlorophyll per area in the sun, also holds for some plants. It is not
expected here, where shade turns the leaves greener, so ข is recorded. The generator leaves
total chlorophyll out and uses thickness, carotenoids, blade size and chlorophyll b to a."""

# property: is it greater in the sun?
SUN_MORE = {"thickness": True, "carotenoid": True, "blade": False, "b_to_a": False}
# (typical value in sun, in shade): um, mg per square metre, square cm, ratio; illustrative.
TYPICAL = {"thickness": (450, 210), "carotenoid": (120, 60), "blade": (40, 70), "b_to_a": (0.28, 0.42)}


def solve(quality="carotenoid", parts=("sun", "shade")):
    """The panel from the sun, and how it compares with the other."""
    return "AB"[parts.index("sun")], "more" if SUN_MORE[quality] else "less"


def check(quality="carotenoid", parts=("sun", "shade")):
    thick = dict(zip("AB", (TYPICAL["thickness"][part == "shade"] for part in parts)))
    sun, shade = TYPICAL[quality]
    return max(thick, key=thick.get), "more" if sun > shade else "less"


PARAMS = {"quality": "carotenoid", "parts": ("sun", "shade")}
VARIANTS = [{"quality": q, "parts": ("shade", "sun")} for q in SUN_MORE if q != "carotenoid"]
ANSWER = solve(**PARAMS)
