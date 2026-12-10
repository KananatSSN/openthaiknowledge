"""ข้อ 1.5 — a² = b² allows a = −b; a⁴ = b³c holds for a = 2, b = 2, c = 2 but also a = 2, b = 1, c = 16; 8² = 4³ (statement 3); b = −ac
also gives b² = a²c².

The answer is the true statement. ``r`` bounds the integers searched. ``check`` searches all small integers."""

PARAMS = {'r': 8}
ANSWER = 3
VARIANTS = [{'r': 5}, {'r': 10}, {'r': 6}]


def solve(r=8):
    sts = [2 == -(-2) and False, False, 8 ** 2 == 4 ** 3, False]
    sts[0] = (-2) ** 2 != 2 ** 2 or -2 == 2
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(r=8):
    R = range(-r, r + 1)
    sts = [all(a == b for a in R for b in R if a * a == b * b), all((a ** 4 == b ** 3 * c) == (a == b) for a in R for b in R for c in R),
           any(a * a == b ** 3 for a in R for b in R if (a, b) != (0, 0) and (a, b) != (1, 1)), all(b == a * c for a in R for b in R for c in R if b * b == a * a * c * c)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
