"""Q77: which plant photosynthesises fastest? Sugar cane in the middle of a field on a bright
day (ก): a C4 plant in full light. A greenhouse fern, a mango in an eclipse and a teak on a
hot traffic island each lack light, water or open pores.

The generator numbers four light curves and asks which belongs to a plant."""

from otk.sets._support.photosynthesis_diagrams import LIGHT_CURVES, light_rate

PLANT = {"C4 in full sun": "sugarcane", "C3 well watered": "rice", "C3 short of water": "dry_rice",
         "shade plant": "fern"}
PARTS = tuple(LIGHT_CURVES)


def solve(case="C4 in full sun", parts=PARTS):
    return parts.index(PLANT[case]) + 1


def check(case="C4 in full sun", parts=PARTS):
    """Read the curves: rank them in full light, and find the one that levels off first."""
    full = {part: light_rate(part, 2000) for part in parts}
    shade = min(parts, key=lambda part: next(light for light in range(0, 2001, 5)
                                             if light_rate(part, light) > 0.8 * full[part]))
    others = sorted((part for part in parts if part != shade), key=full.get)
    chosen = {"shade plant": shade, "C3 short of water": others[0], "C3 well watered": others[1],
              "C4 in full sun": others[2]}[case]
    return parts.index(chosen) + 1


PARAMS = {"case": "C4 in full sun", "parts": PARTS}
VARIANTS = [{"case": c, "parts": (PARTS[2], PARTS[0], PARTS[3], PARTS[1])} for c in PLANT if c != "C4 in full sun"]
ANSWER = solve(**PARAMS)
