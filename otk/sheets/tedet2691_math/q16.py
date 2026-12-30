"""ข้อ 16 — 9,876,504,321 · 1,000.

``check`` builds the number digit by digit; z is the digit in the ten-thousands place."""
PARAMS = {'z': 0}
ANSWER = 6
VARIANTS = [{'z': 7}]


def solve(z=0):
    rest = [d for d in range(9, -1, -1) if d != z]
    number = int(''.join(map(str, rest[:5] + [z] + rest[5:])))
    return number * 1000 // 10 ** 9 % 10


def check(z=0):
    free = set(range(10)) - {z}
    digits = {4: z}
    for place in (9, 8, 7, 6, 5, 3, 2, 1, 0):
        digits[place] = max(free)
        free.remove(digits[place])
    return digits[9 - 3]

