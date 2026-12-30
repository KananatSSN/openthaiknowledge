"""ข้อ 16 — 500 + 100 + 200 − 300 = 500. The answer is the option number.

``check`` takes away the largest number; n lists the numbers after the 500 and o the options."""
PARAMS = {'n': (100, 200, 300), 'o': ('-++', '--+', '+-+', '++-', '---')}
ANSWER = 4
VARIANTS = [{'n': (100, 300, 200), 'o': ('-++', '--+', '+-+', '++-', '---')}]


def solve(n=(100, 200, 300), o=('-++', '--+', '+-+', '++-', '---')):
    value = {w: 500 + sum(v if s == '+' else -v for v, s in zip(n, w)) for w in o if sorted(w) == ['+', '+', '-']}
    return o.index(min(value, key=value.get)) + 1


def check(n=(100, 200, 300), o=('-++', '--+', '+-+', '++-', '---')):
    k = n.index(max(n))
    return o.index('+' * k + '-' + '+' * (2 - k)) + 1

