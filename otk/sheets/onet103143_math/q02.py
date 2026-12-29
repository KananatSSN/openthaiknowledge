"""ข้อ 2 — เห็ด is a flowering plant, so "every flowering plant is a higher plant" is what makes it a higher plant: option 3.

``premise`` is what is said of เห็ด and ``conclusion`` what follows. The answer lists the options that make the argument valid.
``check`` looks for a counterexample among small worlds."""
from itertools import product

PARAMS = {'premise': 'ดอก', 'conclusion': 'สูง'}
ANSWER = '3'
VARIANTS = [{'premise': 'สูง', 'conclusion': 'ดอก'}]
OPTIONS = (('ทุก', 'สูง', 'ดอก'), ('บาง', 'สูง', 'ดอก'), ('ทุก', 'ดอก', 'สูง'), ('บาง', 'ดอก', 'สูง'))


def solve(premise='ดอก', conclusion='สูง'):
    return ', '.join(str(i) for i, o in enumerate(OPTIONS, 1) if o == ('ทุก', premise, conclusion)) or 'ไม่มี'


def check(premise='ดอก', conclusion='สูง'):
    kinds = [{'ดอก': a, 'สูง': b} for a, b in product((False, True), repeat=2)]
    good = []
    for i, (amount, x, y) in enumerate(OPTIONS, 1):
        test = all if amount == 'ทุก' else any
        worlds = [w for w in product(kinds, repeat=3)      # the first plant is เห็ด
                  if w[0][premise] and test(p[y] for p in w if p[x])]
        if all(w[0][conclusion] for w in worlds):
            good.append(str(i))
    return ', '.join(good) or 'ไม่มี'
