"""ข้อ 1 — Add 3, then multiply by 5. The answer is the option number.

``check`` follows each way with the numbers of the equation; o lists the steps."""
from fractions import Fraction

PARAMS = {'o': ('+3 /5', '+3 *5', '-3 /5', '*5 +3', '/5 -3')}
ANSWER = 2
VARIANTS = [{'o': ('+3 /5', '-3 /5', '*5 +3', '+3 *5', '/5 -3')}]


def solve(o=('+3 /5', '+3 *5', '-3 /5', '*5 +3', '/5 -3')):
    return o.index('+3 *5') + 1


def check(o=('+3 /5', '+3 *5', '-3 /5', '*5 +3', '/5 -3')):
    ok = []
    for k, way in enumerate(o, 1):
        a, b, c = Fraction(1, 5), Fraction(-3), Fraction(1)      # ax + b = c
        for step in way.split():
            n = int(step[1:])
            if step[0] in '+-':
                n = n if step[0] == '+' else -n
                b, c = b + n, c + n
            else:
                n = Fraction(n) if step[0] == '*' else Fraction(1, n)
                a, b, c = a * n, b * n, c * n
        if a == 1 and b == 0:
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

