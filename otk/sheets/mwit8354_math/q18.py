"""ข้อ 19 — one building a year for 10 years, the k-th (from 0) with 3 + 2k floors of 10 + 4k rooms: A = Σ (3 + 2k)(10 + 4k) = 4020, and
4020 = 89·45 + 15.

The answer is A mod 45. ``solve`` uses the sums of k and k²; ``check`` adds building by building.
"""

PARAMS = {"f0": 3, "df": 2, "r0": 10, "dr": 4, "years": 10, "m": 45}
ANSWER = 15
VARIANTS = [{"years": 5}, {"df": 1, "dr": 2}, {"m": 7}]
NOTE = "Read as the transcriber did: the first year's building has 3 floors, and ten buildings are built in the ten years."


def solve(f0=3, df=2, r0=10, dr=4, years=10, m=45):
    n = years
    s1, s2 = n * (n - 1) // 2, (n - 1) * n * (2 * n - 1) // 6
    return (n * f0 * r0 + (f0 * dr + df * r0) * s1 + df * dr * s2) % m


def check(f0=3, df=2, r0=10, dr=4, years=10, m=45):
    A, f, r = 0, f0, r0
    for _ in range(years):
        A += f * r
        f, r = f + df, r + dr
    return A % m
