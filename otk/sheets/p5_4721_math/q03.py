"""ข้อ 3 — the pass mark is 90% of 50 = 45, so ตาล (45), แป้ง (47) and เอก (46) pass (option 3).

The answer is the tuple of names, in table order, scoring at least p% of the n questions. ``check`` compares score × 100 with p × n in integers."""

from fractions import Fraction

PARAMS = {'names': ['ตาล', 'ฝ้าย', 'แป้ง', 'ธัน', 'เอก'], 'scores': [45, 44, 47, 43, 46], 'n': 50, 'p': 90}
ANSWER = ('ตาล', 'แป้ง', 'เอก')
VARIANTS = [{'p': 92}, {'scores': [44, 45, 47, 43, 46]}, {'n': 40, 'p': 80, 'scores': [30, 31, 33, 32, 35]}]


def solve(names=['ตาล', 'ฝ้าย', 'แป้ง', 'ธัน', 'เอก'], scores=[45, 44, 47, 43, 46], n=50, p=90):
    mark = Fraction(n * p, 100)
    return tuple(m for m, s in zip(names, scores) if s >= mark)


def check(names=['ตาล', 'ฝ้าย', 'แป้ง', 'ธัน', 'เอก'], scores=[45, 44, 47, 43, 46], n=50, p=90):
    out = ()
    for m, s in zip(names, scores):
        if s * 100 >= p * n:
            out += (m,)
    return out
