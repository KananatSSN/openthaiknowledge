"""ข้อ 31 — (z² − 4)(z² + 9) = 0: ±2 and ±3i, so 2 + 2 + 3 + 3 = 10.

``check`` tests whole numbers on both axes."""
PARAMS = {'c': (5, -36)}
ANSWER = 10
VARIANTS = [{'c': (12, -64)}]


def solve(c=(5, -36)):
    d = (c[0] ** 2 - 4 * c[1]) ** 0.5
    return sum(2 * abs(w) ** 0.5 for w in ((-c[0] + d) / 2, (-c[0] - d) / 2))


def check(c=(5, -36)):
    Z = {complex(k, 0) for k in range(-40, 41)} | {complex(0, k) for k in range(-40, 41)}
    r = [z for z in Z if z ** 4 + c[0] * z ** 2 + c[1] == 0]
    return sum(abs(z) for z in r) if len(r) == 4 else None
