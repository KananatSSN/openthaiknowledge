"""ข้อ 13 — there are 3 + 9 + 27 + 81 = 120 numbers; the place 3·121/4 = 90.75 lies between 6969 and 6993: 6987.

This is the (n + 1) rule taught in Thai schools. ``m`` is the most digits and ``q`` the quartile. ``check`` sorts the numbers."""
from fractions import Fraction

PARAMS = {'m': 4, 'q': 3}
ANSWER = 6987
VARIANTS = [{'q': 1}, {'m': 3}, {'m': 2}]


def solve(m, q):
    def at(place):                                        # digits 1, 2, 3 for 3, 6, 9 count in threes without a zero
        out, unit = 0, 1
        while place:
            place, d = divmod(place - 1, 3)
            out += 3 * (d + 1) * unit
            unit *= 10
        return out
    place, part = divmod(Fraction(q * ((3 ** (m + 1) - 3) // 2 + 1), 4), 1)
    return at(place) + part * (at(place + 1) - at(place))


def check(m, q):
    data = [n for n in range(1, 10 ** m) if set(str(n)) <= set('369')]
    place = Fraction(q * (len(data) + 1), 4)
    k = int(place)
    return data[k - 1] + (place - k) * (data[k] - data[k - 1])
