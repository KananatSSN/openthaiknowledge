"""ข้อ 7 — With b = a + d′ and so on, b + c − d = a and (a + c)/2 = b, while (a + b + c)/3 = b, not d.

``k`` is the place of the last letter (4 for a, b, c, d in a row). The answer lists the statements that always hold.
``check`` tries sequences."""

PARAMS = {'k': 4}
ANSWER = 'ก, ข'
VARIANTS = [{'k': 5}, {'k': 2}]


def solve(k=4):
    # letters as multiples of the step from a: 0, 1, 2, k − 1
    a, b, c, d = 0, 1, 2, k - 1
    return ', '.join(s for s, t in (('ก', a == b + c - d), ('ข', 2 * b == a + c), ('ค', 3 * d == a + b + c)) if t)


def check(k=4):
    left = ['ก', 'ข', 'ค']
    for first in range(-3, 4):
        for step in range(-3, 4):
            terms = [first + n * step for n in range(k + 3)]
            a, b, c, d = *terms[:3], terms[k - 1]
            for s, t in (('ก', a == b + c - d), ('ข', b == (a + c) / 2), ('ค', d == (a + b + c) / 3)):
                if not t and s in left:
                    left.remove(s)
    return ', '.join(left)
