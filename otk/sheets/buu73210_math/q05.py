"""ข้อ 5 — ค่าของเงินปี A เทียบปี B = CPI_B/CPI_A. (ก) 2556 vs 2557: 101.04%; (ข) 2557 vs 2556: 102.79/103.86 = 98.97% ✓;
(ค) 2557 vs 2555: 97.42%; (ง) 2555 vs 2557: 102.65%. Only (ข) is right.

The answer is the tuple of correct options ('ข',). ``check`` counts how many baskets 100 baht buys in each year."""


PARAMS = {"pct": (98.97, 98.97, 95.42, 95.42)}
ANSWER = ('ข',)
VARIANTS = [{"pct": (101.04, 98.97, 95.42, 95.42)}, {"pct": (98.97, 98.97, 97.42, 95.42)}, {"pct": (101.04, 50.0, 97.42, 102.65)}]
TOL = 0

CPI = {2552: 96.60, 2553: 97.19, 2554: 100.0, 2555: 101.18, 2556: 102.79, 2557: 103.86, 2558: 104.59, 2559: 106.75, 2560: 107.71}
_PAIRS = ((2556, 2557), (2557, 2556), (2557, 2555), (2555, 2557))   # (year whose money, compared with year)


def solve(pct=(98.97, 98.97, 95.42, 95.42)):
    return tuple(lab for lab, (a, b), p in zip('กขคง', _PAIRS, pct) if round(100 * CPI[b] / CPI[a], 2) == p)


def check(pct=(98.97, 98.97, 95.42, 95.42)):
    def baskets(year):
        return 100 / CPI[year]

    return tuple(lab for lab, (a, b), p in zip('กขคง', _PAIRS, pct) if abs(100 * baskets(a) / baskets(b) - p) < 0.005)
