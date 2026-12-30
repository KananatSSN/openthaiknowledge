"""ข้อ 11 — F, R, L, Q go back to C, O, I, N. The answer is the option number.

``check`` writes the options in code; c is the code."""
PARAMS = {'c': 'FRLQ', 'o': ['COZY', 'COIN', 'BOLD', 'DOWN', 'DIVE']}
ANSWER = 2
VARIANTS = [{'c': 'GRZQ', 'o': ['COZY', 'COIN', 'BOLD', 'DOWN', 'DIVE']}]


def solve(c='FRLQ', o=['COZY', 'COIN', 'BOLD', 'DOWN', 'DIVE']):
    return o.index(''.join(chr((ord(x) - 65 - 3) % 26 + 65) for x in c)) + 1


def check(c='FRLQ', o=['COZY', 'COIN', 'BOLD', 'DOWN', 'DIVE']):
    letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    return next(k for k, t in enumerate(o, 1) if ''.join((letters * 2)[letters.index(x) + 3] for x in t) == c)

