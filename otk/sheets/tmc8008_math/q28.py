"""ข้อ 28 — 30(x + y + z) + (z − 2x) = 365 gives (1, 4, 7) and (2, 1, 9) with the values 66 and 86.

``check`` tries all numbers; n is the 365."""
PARAMS = {'n': 365}
ANSWER = 86
VARIANTS = [{'n': 366}]


def solve(n=365):
    found = []
    for s in range(3, n // 28 + 1):
        # z = 2x + n − 30s and y = s − x − z
        for x in range(1, s):
            z = 2 * x + n - 30 * s
            y = s - x - z
            if y > 0 and z > 0:
                found.append(x * x + y * y + z * z)
    return max(found)


def check(n=365):
    return max(x * x + y * y + z * z for x in range(1, 15) for y in range(1, 14) for z in range(1, 13) if 28 * x + 30 * y + 31 * z == n)

