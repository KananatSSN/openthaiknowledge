"""Q49: what makes a year ring? The vascular cambium makes secondary xylem of small cells in the dry season (ก),
next to the large cells of the wet season."""

#: Width of each year's ring in the drawn strip, oldest first.
RING_WIDTHS = (170, 176, 82, 160, 262, 168)
PICTURE = {"dry season": "late_wood", "wet season": "early_wood", "driest year": "dry_year", "wettest year": "wet_year"}
#: Mark: (kind, relative cell size at a place, or the ring's position in the strip).
MARKS = {"early_wood": ("place", 1.0), "late_wood": ("place", 0.25), "dry_year": ("ring", 2), "wet_year": ("ring", 4)}


def solve(case="dry season", parts=("early_wood", "late_wood", "dry_year", "wet_year")):
    return parts.index(PICTURE[case]) + 1


def check(case="dry season", parts=("early_wood", "late_wood", "dry_year", "wet_year")):
    """Little water makes small cells and a narrow ring; much water makes the opposite."""
    kind = "place" if "season" in case else "ring"
    size = {part: value if kind == "place" else RING_WIDTHS[value] for part, (k, value) in MARKS.items() if k == kind}
    pick = min if case.startswith("dr") else max
    return parts.index(pick(size, key=size.get)) + 1


PARAMS = {"case": "dry season", "parts": ("early_wood", "late_wood", "dry_year", "wet_year")}
VARIANTS = [{"case": c, "parts": ("dry_year", "early_wood", "wet_year", "late_wood")} for c in PICTURE if c != "dry season"]
ANSWER = solve(**PARAMS)
