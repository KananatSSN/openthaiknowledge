"""ข้อ 30 — f(10) = 21f(1) + 34f(2) = 2013 gives f(2) ≡ 3 (mod 21), so at most 45, with f(1) = 23.

``check`` runs the sequence for every start; v is f(10)."""
PARAMS = {'v': 2013}
ANSWER = 45
VARIANTS = [{'v': 2556}]


def solve(v=2013):
    return max(b for b in range(1, v // 34 + 1) if v > 34 * b and (v - 34 * b) % 21 == 0)


def check(v=2013):
    best = 0
    for a in range(1, v // 21 + 1):
        for b in range(1, v // 34 + 1):
            p, q = a, b
            for _ in range(8):
                p, q = q, p + q
            if q == v:
                best = max(best, b)
    return best
