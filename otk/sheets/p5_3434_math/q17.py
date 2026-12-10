"""ข้อ 17 — each pupil claps once, every third pupil twice; 28 pupils give 28 + 9 = 37 claps (option 2).

The answer is the number of pupils n with n + ⌊n/3⌋ = claps. ``check`` counts claps pupil by pupil."""

PARAMS = {'claps': 37, 'k': 3}
ANSWER = 28
VARIANTS = [{'claps': 40}, {'k': 4}, {'claps': 25, 'k': 2}]


def solve(claps=37, k=3):
    hits = [n for n in range(claps + 1) if n + n // k == claps]
    return hits[0] if len(hits) == 1 else None


def check(claps=37, k=3):
    c = 0
    for n in range(1, claps + 1):
        c += 2 if n % k == 0 else 1
        if c == claps:
            return n
    return None
