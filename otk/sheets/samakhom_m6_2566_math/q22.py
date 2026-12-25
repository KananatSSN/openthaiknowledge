"""ข้อ 22 — modulo 3, f(x) ≡ x + 2 and fₙ(x) ≡ x + 2n; with y = f(x) the test is yʸ ≡ x + 2y, which holds for x ≡ 0, 2, 5 (mod 6): 271.

``low`` and ``high`` are the ends. ``solve`` counts by remainders of 6; ``check`` works with the real powers for each x."""
PARAMS = {'low': 2023, 'high': 2566}
ANSWER = 271
VARIANTS = [{'low': 1, 'high': 6}, {'low': 1, 'high': 100}, {'low': 7, 'high': 1000}]


def solve(low, high):
    good = []
    for r in range(6):
        y = (r + 2) % 3
        odd = r % 2                                       # y = x³ + 2 is odd exactly when x is
        power = 0 if y == 0 else 1 if y == 1 or not odd else 2
        if (power - r - 2 * y) % 3 == 0:
            good.append(r)
    return sum((high - r) // 6 - (low - 1 - r) // 6 for r in good)


def check(low, high):
    count = 0
    for x in range(low, high + 1):
        y = x ** 3 + 2
        seen = [x % 3]                                    # the remainders of x, f₁(x), f₂(x), …
        while len(seen) == 1 or seen[-1] != seen[0]:
            seen.append((seen[-1] ** 3 + 2) % 3)
        count += (pow(y, y, 3) - seen[y % (len(seen) - 1)]) % 3 == 0
    return count
