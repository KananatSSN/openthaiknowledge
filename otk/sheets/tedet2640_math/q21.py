"""ข้อ 21 — A or C is 1, 2, 5, 6, 7, 8 and D is 2, 3, 4, 5. The answer is the option number.

``check`` tests every part; the parts are numbered clockwise from the top, o lists the options."""
PARAMS = {'o': ('25', '5', '2', '34', '12345678')}
ANSWER = 1
VARIANTS = [{'o': ('5', '25', '2', '34', '12345678')}]


def solve(o=('25', '5', '2', '34', '12345678')):
    a, b, c, d = map(set, ('5678', '4567', '12678', '2345'))
    assert a | b == set('45678') and a & b == set('567')
    return [set(t) for t in o].index((a | c) & d) + 1


def check(o=('25', '5', '2', '34', '12345678')):
    card = {'A': '5678', 'C': '12678', 'D': '2345'}
    shade = ''.join(p for p in '12345678' if p in card['D'] and (p in card['A'] or p in card['C']))
    return o.index(shade) + 1

