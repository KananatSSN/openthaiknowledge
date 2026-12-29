"""ข้อ 45 — Q₁ = 49.5 + 10·3/6 = 54.5, D₅ = 59.5 + 10·7/11 = 65.9 and P₈₀ = 69.5 + 10·8/11 = 76.8; the differences are 4.5, 10.9 and 16.8.

``check`` finds the places by counting along the classes."""
PARAMS = {'marks': (50, 55, 60)}
ANSWER = '1'
VARIANTS = [{'marks': (70, 60, 65)}]
_F = (2, 5, 6, 11, 11, 4, 1)


def _pick(a, b, c):
    return ', '.join(str(i) for i, v in enumerate((a < b, a > c, a > b, b > c), 1) if v) or '5'


def solve(marks=(50, 55, 60)):
    q, d, p = 49.5 + 10 * (10 - 7) / 6, 59.5 + 10 * (20 - 13) / 11, 69.5 + 10 * (32 - 24) / 11
    return _pick(abs(marks[0] - q), abs(marks[1] - d), abs(marks[2] - p))


def check(marks=(50, 55, 60)):
    def place(share):
        x, step, left = 29.5, 0.001, share * sum(_F)
        while left > 0:
            left -= _F[int((x - 29.5) // 10)] * step / 10
            x += step
        return x
    return _pick(*(abs(m - place(s)) for m, s in zip(marks, (0.25, 0.5, 0.8))))
