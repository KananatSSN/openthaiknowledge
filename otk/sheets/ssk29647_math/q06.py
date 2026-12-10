"""ข้อ 1.6 — |a| = 2 with a < 2 leaves a = −2 (true); a × 0 = 0 for every a; a + 0 = −25 fails at a = 5; 3 × 3 > 9 is false: option 1.

The answer is the true sentence. ``check`` tries every integer in a range."""

PARAMS = {'r': 30}
ANSWER = 1
VARIANTS = [{'r': 10}, {'r': 50}, {'r': 5}]


def solve(r=30):
    sts = [[a for a in range(-r, r + 1) if abs(a) == 2 and a < 2] == [-2],
           [a for a in range(-r, r + 1) if a * 0 == 0] == [0], 5 + 0 == -15 + (-10), 3 * 3 > 9]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(r=30):
    sts = [all(a == -2 for a in range(-r, r + 1) if abs(a) == 2 and a < 2) and any(abs(a) == 2 and a < 2 for a in range(-r, r + 1)),
           all(a == 0 for a in range(-r, r + 1) if a * 0 == 0), (lambda a: a + 0 == -25)(5), (lambda a: 3 * a > 9)(3)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
