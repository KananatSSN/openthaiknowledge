"""ข้อ 13 — (x + a)/(x + b)² ≥ 0 holds for x ≥ −a except x = −b; the set is the open (1, ∞) only when −a = −b = 1:
a = b = −1, a + b = −2.

The answer is a + b for the solution set (s, ∞). ``check`` searches integer a, b and tests the set on sample
points."""

PARAMS = {'s': 1}
ANSWER = -2
VARIANTS = [{'s': 4}, {'s': -3}, {'s': 0}]


def solve(s=1):
    return -2 * s


def check(s=1):
    xs = [s + k / 4 for k in range(-40, 41)]
    hits = []
    for a in range(-20, 21):
        for b in range(-20, 21):
            sol = [x for x in xs if x + b != 0 and (x + a) / (x + b) ** 2 >= 0]
            if sol == [x for x in xs if x > s]:
                hits.append(a + b)
    return hits[0] if len(set(hits)) == 1 and hits else None
