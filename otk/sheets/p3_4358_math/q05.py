"""ข้อ 5 — มาย 101.50, มิ้น 152, แมน 102, แนน 154 baht: แนน has the most (option 4).

Each person's money is a list of (face value, count). The answer is the person with the most. ``check`` compares in satang with every other person."""

from fractions import Fraction

PARAMS = {'people': {'มาย': [(100, 1), (0.25, 6)], 'มิ้น': [(50, 3), (0.5, 4)], 'แมน': [(20, 5), (1, 2)], 'แนน': [(10, 15), (0.5, 8)]}}
ANSWER = "แนน"
VARIANTS = [{'people': {'มาย': [(100, 1), (0.25, 6)], 'มิ้น': [(50, 3), (0.5, 10)], 'แมน': [(20, 5), (1, 2)], 'แนน': [(10, 15), (0.5, 8)]}}, {'people': {'มาย': [(100, 1), (0.25, 6)], 'มิ้น': [(50, 3), (0.5, 4)], 'แมน': [(20, 8), (1, 2)], 'แนน': [(10, 15), (0.5, 8)]}}, {'people': {'มาย': [(100, 2), (0.25, 6)], 'มิ้น': [(50, 3), (0.5, 4)], 'แมน': [(20, 5), (1, 2)], 'แนน': [(10, 15), (0.5, 8)]}}]


def solve(people={'มาย': [(100, 1), (0.25, 6)], 'มิ้น': [(50, 3), (0.5, 4)], 'แมน': [(20, 5), (1, 2)], 'แนน': [(10, 15), (0.5, 8)]}):
    def total(m):
        return sum(Fraction(str(v)) * k for v, k in m)
    v = {p: total(m) for p, m in people.items()}
    best = max(v.values())
    hits = [p for p in v if v[p] == best]
    return hits[0] if len(hits) == 1 else None


def check(people={'มาย': [(100, 1), (0.25, 6)], 'มิ้น': [(50, 3), (0.5, 4)], 'แมน': [(20, 5), (1, 2)], 'แนน': [(10, 15), (0.5, 8)]}):
    def satang(m):
        t = 0
        for v, k in m:
            for _ in range(k):
                t += round(v * 100)
        return t
    s = {p: satang(m) for p, m in people.items()}
    for p in s:
        if all(s[p] > s[q] for q in s if q != p):
            return p
    return None
