"""ข้อ 26 — a = 9 and −3 ≤ b ≤ 3, c = b + 4. a + 2b + 3c = 21 + 5b ≤ 36 (ก); the greatest sum of cubes is
729 + 27 + 343 = 1099, not 1085: only ก.

90 is ``R`` and ``claims`` are 36 and 1085. ``check`` tries all whole numbers."""
import math

PARAMS = {'R': 90, 'claims': (36, 1085)}
ANSWER = 'ก'
VARIANTS = [{'claims': (36, 1099)}, {'R': 85}, {'R': 85, 'claims': (30, 953)}]


def solve(R, claims):
    # both expressions grow with b, so only the greatest b for each a matters
    pairs = [(a, math.isqrt(R - a * a)) for a in range(9, math.isqrt(R) + 1)]
    line = max(4 * a + 5 * b - 15 for a, b in pairs)
    cubes = max(a ** 3 + b ** 3 + (a + b - 5) ** 3 for a, b in pairs)
    return ('ก' if line <= claims[0] else '') + ('ข' if cubes == claims[1] else '') or 'ไม่มี'


def check(R, claims):
    rows = [(a, b, c) for a in range(9, 20) for b in range(-20, 21) for c in range(-40, 41)
            if a * a + b * b <= R and a + b == 5 + c]
    first = all(a + 2 * b + 3 * c <= claims[0] for a, b, c in rows)
    second = max(a ** 3 + b ** 3 + c ** 3 for a, b, c in rows) == claims[1]
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
