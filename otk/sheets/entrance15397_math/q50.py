"""ข้อ 50 — Multiply Y = c + bX₁ + aX₂ by 1, X₁ and X₂ and add over the data.

``check`` compares the options with the slopes of the sum of squared errors."""
PARAMS = {'U': (-1, 0, 2, 3, 5)}
ANSWER = '2'
VARIANTS = [{'U': (0, 1, 1, 0, 1)}]              # here X₁ = X₂, and all four agree
_Y = (2, 1, 4, 3, 7)
# for each option, the powers (of X₁, of X₂) multiplied by c, b and a in the second and third equations
_O = ((((1, 0), (2, 0), (1, 1)), ((1, 1), (2, 1), (1, 2))), (((1, 0), (2, 0), (1, 1)), ((0, 1), (1, 1), (0, 2))),
      (((1, 0), (2, 0), (0, 1)), ((0, 1), (1, 0), (0, 1))), (((1, 0), (2, 0), (1, 2)), ((1, 1), (2, 2), (3, 3))))


def solve(U=(-1, 0, 2, 3, 5)):
    return '2' if any(u * u != u for u in U) else '1, 2, 3, 4'


def check(U=(-1, 0, 2, 3, 5)):
    def error(c, b, a):
        return sum((y - c - b * u - a * u * u) ** 2 for u, y in zip(U, _Y))
    good = [True] * 4
    for c, b, a in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, -1, 3)):
        want = ((error(c, b + 1, a) - error(c, b - 1, a)) / 2, (error(c, b, a + 1) - error(c, b, a - 1)) / 2)
        for i, o in enumerate(_O):
            for eq, w, left in zip(o, want, ((1, 0), (0, 1))):
                rhs = sum(k * sum(u ** p * (u * u) ** q for u in U) for k, (p, q) in zip((c, b, a), eq))
                lhs = sum(u ** left[0] * (u * u) ** left[1] * y for u, y in zip(U, _Y))
                good[i] = good[i] and -2 * (lhs - rhs) == w
    return ', '.join(str(i) for i, g in enumerate(good, 1) if g)
