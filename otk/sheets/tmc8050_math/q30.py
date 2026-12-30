"""ข้อ 30 — a₁₀ = 21a₁ + 34a₂ = 2556; the least a₂ that fits is 6, so a₁ = 112.

``check`` runs the sequence for every start; v is a₁₀."""
PARAMS = {'v': 2556}
ANSWER = 112
VARIANTS = [{'v': 2013}]


def solve(v=2556):
    b = next(b for b in range(1, 22) if (v - 34 * b) % 21 == 0)
    return (v - 34 * b) // 21


def check(v=2556):
    best = None
    for a in range(1, v):
        for b in range(1, v // 34 + 1):
            p, q = a, b
            for _ in range(8):
                p, q = q, p + q
                if q > v:
                    break
            else:
                if q == v:
                    best = a
        if best is None and a > v // 21 or 21 * a > v:
            break
    return best
