"""ข้อ 19 — (b) and (c). The answer is the option number.

``check`` counts people; o lists the options."""
from fractions import Fraction

PARAMS = {'o': ['a', 'ac', 'bc', 'abd', 'bcd']}
ANSWER = 3
VARIANTS = [{'o': ['ac', 'bc', 'abd', 'bcd', 'a']}]


def solve(o=['a', 'ac', 'bc', 'abd', 'bcd']):
    went = {2016: 90, 2017: 84, 2018: 87}
    why = {2016: (470, 272, 210, 48), 2017: (495, 221, 216, 68), 2018: (451, 270, 200, 79)}
    rank = {tuple(sorted(range(4), key=lambda i: -w[i])) for w in why.values()}
    true = [went[2017] > went[2016], 4000 * (100 - went[2017]) // 100 == 640, len(rank) == 1,
            4500 * (100 - went[2018]) * why[2018][2] >= 900 * 100 * 1000]
    return o.index(''.join(c for c, t in zip('abcd', true) if t)) + 1


def check(o=['a', 'ac', 'bc', 'abd', 'bcd']):
    share = Fraction(4000 * 84, 100)
    holds = {'a': share / 4000 > Fraction(3510, 3900), 'b': 4000 - share == 640,
             'c': all(w[0] > w[1] > w[2] > w[3] for w in ((47.0, 27.2, 21.0, 4.8), (49.5, 22.1, 21.6, 6.8), (45.1, 27.0, 20.0, 7.9))),
             # not even all 585 people who stayed at home reach 900
             'd': 4500 - Fraction(4500 * 87, 100) >= 900}
    return next(k for k, s in enumerate(o, 1) if all(holds[c] == (c in s) for c in 'abcd'))

