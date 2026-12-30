"""ข้อ 14 — b3 is M, c4 is I, a2 is L and d1 is K. The answer is the option number.

``check`` writes the options in code; t is the coded word."""
PARAMS = {'t': 'b3 c4 a2 d1', 'o': ('MAIL', 'MILK', 'MAZE', 'MATH', 'MIND')}
ANSWER = 2
VARIANTS = [{'t': 'b3 c2 a1 b1', 'o': ('MAIL', 'MILK', 'MAZE', 'MATH', 'MIND')}]


def solve(t='b3 c4 a2 d1', o=('MAIL', 'MILK', 'MAZE', 'MATH', 'MIND')):
    rows = ('THDK', 'LRAN', 'WMOS', 'ZPIE')
    return o.index(''.join(rows[int(x[1]) - 1]['abcd'.index(x[0])] for x in t.split())) + 1


def check(t='b3 c4 a2 d1', o=('MAIL', 'MILK', 'MAZE', 'MATH', 'MIND')):
    code = {ch: 'abcd'[k % 4] + str(k // 4 + 1) for k, ch in enumerate('THDKLRANWMOSZPIE')}
    assert ' '.join(code[ch] for ch in 'APPLE') == 'c2 b4 b4 a2 d4'
    return [' '.join(code[ch] for ch in w) == t for w in o].index(True) + 1

