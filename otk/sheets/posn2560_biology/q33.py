"""Q33: what is right about stomata? They open because potassium ions move into the
guard cells (ค); water follows, and the swollen cells bow apart.

The generator shows a pore opening or closing and asks which way ions and water went."""


def solve(before=0, after=8):
    """From the pore's width in micrometres: (potassium, water), "in" or "out"."""
    return ("in", "in") if after > before else ("out", "out")


def check(before=0, after=8):
    """Try both ion movements. Water runs to the side with more solute, and the turgor
    from water taken in is what widens the pore."""
    outside, found = 300, []
    for ions, step in (("in", 100), ("out", -100)):
        water = "in" if outside + step > outside else "out"
        widens = water == "in"
        if widens == (after - before > 0):
            found.append((ions, water))
    return found[0] if len(found) == 1 else None


PARAMS = {"before": 0, "after": 8}
VARIANTS = [{"before": 8, "after": 0}, {"before": 3, "after": 10}, {"before": 9, "after": 2}]
ANSWER = solve(**PARAMS)
