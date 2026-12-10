"""ข้อ 35 — 256 = 2⁸ = 4⁴ = 16² = 256¹: x − 1 = 4 with 3y − 5 = 4 (y = 3) and x − 1 = 1 with 3y − 2 = 256 (y = 86) work, so x is 5 or
2 and the sum is 7.

The answer is the sum of the x. ``check`` searches x and y."""

PARAMS = {'v': 256, 'k': 3}
ANSWER = 7
VARIANTS = [{'v': 64}, {'k': 2}, {'v': 81}]


def solve(v=256, k=3):
    xs = set()
    for e in range(1, v.bit_length() + 1):
        b = round(v ** (1 / e))
        for base in {b - 1, b, b + 1}:
            for sb in (base, -base):
                if sb ** e == v:
                    x = e + 1
                    if (sb + x) % k == 0 and (sb + x) // k > 0:
                        xs.add(x)
    return sum(xs)


def check(v=256, k=3):
    xs = {x for x in range(1, 40) for y in range(1, 2000) if x > 1 and (k * y - x) ** (x - 1) == v}
    return sum(xs)
