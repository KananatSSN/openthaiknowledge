"""ข้อ 28 — 30(x + y + z) + (z − x) = 366 gives x + y + z = 12 and z = x + 6: (1, 4, 7) and (2, 2, 8) with 66 and 72.

``check`` tries all numbers; n is the 366."""
PARAMS = {'n': 366}
ANSWER = 72
VARIANTS = [{'n': 365}]


def solve(n=366):
    best = 0
    for total in range(3, n // 29 + 1):
        gap = n - 30 * total                                # z − x
        for x in range(max(1, 1 - gap), total):
            y, z = total - 2 * x - gap, x + gap
            if y > 0:
                best = max(best, x * x + y * y + z * z)
    return best


def check(n=366):
    return max(x * x + y * y + z * z for x in range(1, n // 29 + 1) for y in range(1, n // 30 + 1)
               for z in range(1, n // 31 + 1) if 29 * x + 30 * y + 31 * z == n)

