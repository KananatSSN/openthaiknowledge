"""ข้อ 23 — 236 △ = 1000 ☆ + 111 △, so 125 △ = 1000 ☆.

``check`` carries column by column; n lists the triangles in the hundreds, tens and ones."""
PARAMS = {'n': (2, 3, 6)}
ANSWER = 18
VARIANTS = [{'n': (4, 8, 6)}]


def solve(n=(2, 3, 6)):
    found = [10 * s + t for s in range(1, 10) for t in range(1, 10) if s != t and (100 * n[0] + 10 * n[1] + n[2]) * t == 1000 * s + 111 * t]
    return found[0] if len(found) == 1 else None


def check(n=(2, 3, 6)):
    good = []
    for t in range(1, 10):
        carry, fits = 0, True
        for count in n[::-1]:
            carry, digit = divmod(count * t + carry, 10)
            fits = fits and digit == t
        if fits and 0 < carry < 10 and carry != t:
            good.append(10 * carry + t)
    return good[0] if len(good) == 1 else None

