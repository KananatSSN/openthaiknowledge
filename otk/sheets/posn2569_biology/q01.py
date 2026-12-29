"""Q1: why does a cell store glucose as a polysaccharide? It disturbs the water balance least (ง).
Osmosis follows the number of dissolved particles, not their mass. The generator shows the same
48 glucose units as 48, 24, 8 or 1 molecules."""

UNITS = 48
CHAIN = {"free_glucose": 1, "maltose": 2, "short_chains": 6, "glycogen": 48}  # units in one molecule
SHARE = {"half": 2, "sixth": 6}  # this many times fewer particles than free glucose


def solve(case="least", parts=("free_glucose", "maltose", "short_chains", "glycogen")):
    count = [UNITS // CHAIN[part] for part in parts]
    target = {"least": min(count), "most": max(count)}.get(case) or UNITS // SHARE[case]
    return "ABCD"[count.index(target)]


def check(case="least", parts=("free_glucose", "maltose", "short_chains", "glycogen")):
    """Osmotic pressure (atm) of each store in one volume, 1 mol of glucose units in 10 L at 298 K."""
    pressure = {mark: 0.0821 * 298 * 0.1 / CHAIN[part] for mark, part in zip("ABCD", parts)}
    ranked = sorted(pressure, key=pressure.get)
    if case in ("least", "most"):
        return ranked[0 if case == "least" else -1]
    free = pressure[ranked[-1]]
    return next(m for m in ranked if abs(pressure[m] * SHARE[case] - free) < 1e-9)


PARAMS = {"case": "least", "parts": ("free_glucose", "maltose", "short_chains", "glycogen")}
VARIANTS = [{"case": c, "parts": ("short_chains", "free_glucose", "glycogen", "maltose")}
            for c in ("most", "half", "sixth")]
ANSWER = solve(**PARAMS)
