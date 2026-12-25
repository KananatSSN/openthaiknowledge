"""Q69: what is the first step of translation? The small ribosomal subunit binds the mRNA
(ข).

The generator shows four moments of translation out of order and asks for one by its turn."""

ORDER = ("small_subunit", "large_subunit", "growing", "release")
# moment: (subunits on the mRNA, amino acids joined so far)
SEEN = {"small_subunit": (1, 0), "large_subunit": (2, 1), "growing": (2, 5), "release": (0, 8)}


def solve(turn=1, parts=ORDER):
    return "ABCD"[parts.index(ORDER[turn - 1])]


def check(turn=1, parts=ORDER):
    """The chain only ever gets longer, so sort the panels by it."""
    by_length = sorted(zip("ABCD", parts), key=lambda pair: SEEN[pair[1]][1])
    return by_length[turn - 1][0]


PARAMS = {"turn": 1, "parts": ORDER}
VARIANTS = [{"turn": n, "parts": ("growing", "small_subunit", "release", "large_subunit")} for n in (2, 3, 4)]
ANSWER = solve(**PARAMS)
