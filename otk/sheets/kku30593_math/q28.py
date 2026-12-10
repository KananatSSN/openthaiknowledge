"""ข้อ 28 — 98…(k digits) × 9 + (8 − k) gives k + 1 eights; nine eights need k = 8: 98,765,432 × 9 + 0 (option 3).

The answer is the option. ``check`` multiplies each option out."""

PARAMS = {'eights': 9}
ANSWER = 3
VARIANTS = [{'eights': 7}, {'eights': 8}, {'eights': 6}]


def solve(eights=9):
    k = eights - 1
    opts = {1: 6, 2: 7, 3: 8, 4: 9}
    hits = [o for o, d in opts.items() if d == k]
    return hits[0] if hits else None


def check(eights=9):
    opts = {1: (987654, 2), 2: (9876543, 1), 3: (98765432, 0), 4: (987654321, 0)}
    hits = [o for o, (a, b) in opts.items() if a * 9 + b == int("8" * eights)]
    return hits[0] if hits else None
