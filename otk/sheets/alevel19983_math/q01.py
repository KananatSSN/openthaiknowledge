"""ข้อ 1 — The negation of "if all pass, some get a prize" is "all pass, and nobody gets a prize".

The parameters are the two quantifiers. ``check`` tests the four candidates on small classes."""
from itertools import product

PARAMS = {'first': 'ทุก', 'second': 'บาง'}
ANSWER = 'นักเรียนทุกคนสอบผ่าน และนักเรียนทุกคนไม่ได้รับรางวัล'
VARIANTS = [{'first': 'บาง'}, {'second': 'ทุก'}, {'first': 'บาง', 'second': 'ทุก'}]


def text(a, b):
    return f'นักเรียน{a}คนสอบผ่าน และนักเรียน{b}คนไม่ได้รับรางวัล'


def solve(first='ทุก', second='บาง'):
    return text(first, 'ทุก' if second == 'บาง' else 'บาง')


def check(first='ทุก', second='บาง'):
    q = {'ทุก': all, 'บาง': any}
    classes = [c for n in (1, 2, 3) for c in product(product((True, False), repeat=2), repeat=n)]

    def negated(c):
        return q[first](p for p, _ in c) and not q[second](w for _, w in c)
    fits = [text(a, b) for a in q for b in q
            if all((q[a](p for p, _ in c) and q[b](not w for _, w in c)) == negated(c) for c in classes)]
    assert len(fits) == 1
    return fits[0]
