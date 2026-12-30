"""ข้อ 1 — Mercury, Venus, earth. The answer is the option number.

``check`` counts the nearer planets; o lists the distances."""
PARAMS = {'o': [149600000, 227940000, 57910000, 778340000, 108210000]}
ANSWER = 1
VARIANTS = [{'o': [227940000, 57910000, 778340000, 108210000, 149600000]}]


def solve(o=[149600000, 227940000, 57910000, 778340000, 108210000]):
    return o.index(sorted(o)[2]) + 1


def check(o=[149600000, 227940000, 57910000, 778340000, 108210000]):
    return next(k for k, x in enumerate(o, 1) if sum(y < x for y in o) == 2)

