"""ข้อ 9 — with m = (b − 2)z the equations leave a = (2 − m)/(−1 − 3m), so a = −2, b = 2, y = −1 and x + z = 1: always −7.

``right`` holds the right sides. The answer lists the values. ``solve`` runs through m; ``check`` tries a, b and z."""
PARAMS = {'right': (3, 1, 2)}
ANSWER = (-7,)
VARIANTS = [{'right': (2, 0, 1)}, {'right': (5, 1, 2)}, {'right': (7, 2, 5)}]


def solve(right):
    p, q, r = right
    d = r - q                                             # x + (3 − b)z = d, so x = d − z + m and y = r − 3d − 3m
    out = set()
    for m in range(-60, 61):
        y = r - 3 * d - 3 * m
        if y and (p - d - m) % y == 0 and p != d + m:
            a = (p - d - m) // y
            for z in range(-60, 61):
                if z and m % z == 0 and 2 + m // z and d - z + m:
                    out.add(2 * (d + m) - 3 * y + 3 * a * (2 + m // z))
    return tuple(sorted(out))


def check(right):
    p, q, r = right
    out = set()
    R = [k for k in range(-45, 46) if k]
    for b in R:
        for z in R:
            x = r - q - (3 - b) * z
            y = r - 3 * x - 3 * z
            if x and y:
                for a in R:
                    if x + a * y + z == p and 2 * x + y + b * z == q:
                        out.add(2 * x - 3 * y + 2 * z + 3 * a * b)
    return tuple(sorted(out))
