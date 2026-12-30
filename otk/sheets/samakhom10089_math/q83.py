"""ข้อ 83 — (−2ω²)(−2ω) = 4 and [(1 − ω)(1 − ω²)]² = 3² = 9: both statements hold.

``check`` uses exact arithmetic with ω² = −1 − ω; e is the last exponent in statement 2."""
PARAMS = {'e': 5}
ANSWER = '1, 2'
VARIANTS = [{'e': 7}]


def solve(e=5):
    # the last two factors multiply to 3 only when the exponents 4 and e leave remainders 1 and 2
    return '1, 2' if e % 3 == 2 else '1'


def check(e=5):
    def mul(p, q):
        # (a + bω)(c + dω) with ω² = −1 − ω
        a, b, c, d = *p, *q
        return a * c - b * d, a * d + b * c - b * d

    def w(n):
        out = (1, 0)
        for _ in range(n):
            out = mul(out, (0, 1))
        return out

    def add(*terms):
        return sum(k * t[0] for k, t in terms), sum(k * t[1] for k, t in terms)
    one = mul(add((1, w(0)), (1, w(1)), (-1, w(2))), add((1, w(0)), (-1, w(1)), (1, w(2)))) == (4, 0)
    product = (1, 0)
    for n in (1, 2, 4, e):
        product = mul(product, add((1, w(0)), (-1, w(n))))
    return ', '.join(k for k, ok in (('1', one), ('2', product == (9, 0))) if ok)
