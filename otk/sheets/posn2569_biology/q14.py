"""Q14: change in mass of tissues A and B in sucrose. A tissue gains below its balance point and loses
above it. A balances at 8 % and B at 2 %, so B in 8 % sucrose loses water and shrinks (ค). ก is false, as
A holds the more concentrated sap; ข is false, as A still gains at 4 %.

Figure (read from the graph, % change at 0, 2, ... 20 % sucrose): see A and B.
"""

A = (14, 10, 7, 5, 0, -3, -10, -13, -15, -18, -20)
B = (4, 0, -5, -9, -11, -17, -21, -25, -28, -31, -33)


def solve(case="opposite", a=A, b=B, options=(0, 4, 8, 12)):
    """From the two balance points only."""
    low, high = sorted(2 * line.index(0) for line in (a, b))
    fits = {"both gain": lambda x: x < low, "opposite": lambda x: low < x < high,
            "both lose": lambda x: x > high, "unchanged": lambda x: x == high}[case]
    found = [x for x in options if fits(x)]
    return found[0] if len(found) == 1 else None


def check(case="opposite", a=A, b=B, options=(0, 4, 8, 12)):
    """Read both lines at every option and look at the signs."""
    def fits(x):
        pair = a[x // 2], b[x // 2]
        return {"both gain": min(pair) > 0, "opposite": pair[0] * pair[1] < 0,
                "both lose": max(pair) < 0, "unchanged": 0 in pair and min(pair) < 0}[case]
    found = [x for x in options if fits(x)]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "opposite", "a": A, "b": B, "options": (0, 4, 8, 12)}
VARIANTS = [{"case": c, "a": B, "b": A, "options": (16, 8, 6, 0)} for c in ("both gain", "both lose", "unchanged")]
ANSWER = solve(**PARAMS)
