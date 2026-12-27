"""Q78: which statement about photosynthesis is right? Higher plants can use visible light
(ข). The range does not change with the season, and blue light has the shorter waves.

The generator numbers four curves against wavelength and asks for one."""

from otk.sets._support.photosynthesis_diagrams import SPECTRA, absorbed

CURVE = {"peaks at 430 and 662": "chlorophyll_a", "peaks at 453 and 642": "chlorophyll_b",
         "nothing in red": "carotenoid", "never zero": "action"}
PARTS = tuple(SPECTRA)


def solve(case="never zero", parts=PARTS):
    return parts.index(CURVE[case]) + 1


def check(case="never zero", parts=PARTS):
    """Measure the curves themselves."""
    def top(part, low, high):
        return max(range(low, high), key=lambda wave: absorbed(part, wave))
    fits = {"peaks at 430 and 662": lambda p: top(p, 400, 500) < 435 and top(p, 600, 700) > 655,
            "peaks at 453 and 642": lambda p: abs(top(p, 400, 500) - 453) < 3 and abs(top(p, 600, 700) - 642) < 3,
            "nothing in red": lambda p: absorbed(p, 650) < 0.01,
            "never zero": lambda p: min(absorbed(p, wave) for wave in range(400, 701)) > 0.1}[case]
    found = [mark for mark, part in enumerate(parts, 1) if fits(part)]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "never zero", "parts": PARTS}
VARIANTS = [{"case": c, "parts": (PARTS[2], PARTS[0], PARTS[3], PARTS[1])} for c in CURVE if c != "never zero"]
ANSWER = solve(**PARAMS)
