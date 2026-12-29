"""ข้อ 22 — Sides 100 and 200 give 20,000 square metres: 4,000 trees.

``check`` tries every width."""
PARAMS = {'wire': 400}
ANSWER = 4000
VARIANTS = [{'wire': 200}]


def solve(wire=400):
    return wire * wire / 8 / 5


def check(wire=400):
    return max(w * (wire - 2 * w) for w in (k / 4 for k in range(2 * wire + 1))) / 5
