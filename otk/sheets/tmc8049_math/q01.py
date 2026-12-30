"""ข้อ 1 — x² > 0 holds for every x except 0.

``check`` tests a net of numbers; c adds a constant on the left. The answer lists the numbers of the net left out."""
PARAMS = {'c': 0}
ANSWER = '(−∞, 0) ∪ (0, ∞)'
VARIANTS = [{'c': 1}]


def solve(c=0):
    return 'R' if c > 0 else '(−∞, 0) ∪ (0, ∞)'


def check(c=0):
    out = [k / 8 for k in range(-400, 401) if not k / 8 * (k / 8 + 1) + c > k / 8]
    return {(): 'R', (0.0,): '(−∞, 0) ∪ (0, ∞)'}[tuple(out)]
