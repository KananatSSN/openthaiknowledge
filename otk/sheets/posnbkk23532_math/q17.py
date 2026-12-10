"""ข้อ 17 — (6a + b)² − (a + 6b)² = 35(a² − b²) = 4900, so a² − b² = 140; the even factor pairs give ab ∈ {±1224, ±24}, least non-negative 24.

The answer is the least ab ≥ 0 for the right side R. ``check`` tries a and b."""

PARAMS = {'R': 4900}
ANSWER = 24
VARIANTS = [{'R': 2100}, {'R': 3360}, {'R': 1680}]


def solve(R=4900):
    assert R % 35 == 0
    N = R // 35
    best = None
    for u in range(1, N + 1):
        if N % u == 0 and (u + N // u) % 2 == 0:
            v_ = N // u
            a, b = (u + v_) // 2, (v_ - u) // 2
            for x in (a * b, -a * b):
                if x >= 0:
                    best = x if best is None else min(best, x)
    return best


def check(R=4900):
    best = None
    for a in range(-400, 401):
        for b in range(-400, 401):
            if (6 * a + b) ** 2 - (a + 6 * b) ** 2 == R and a * b >= 0:
                best = a * b if best is None else min(best, a * b)
    return best
