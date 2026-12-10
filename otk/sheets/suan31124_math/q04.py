"""ข้อ 4 — the pattern repeats every 7 symbols with three ⊕; 1149 = 7 × 164 + 1, so 492 + 1 = 493.

The answer is the count of ⊕. ``check`` writes out the symbols."""

PARAMS = {'block': 'PSXTPPX', 'n': 1149}
ANSWER = 493
VARIANTS = [{'n': 1000}, {'n': 7}, {'block': 'PSX'}]
NOTE = 'Symbols are coded P = ⊕, S = □, X = ⊗, T = △.'


def solve(block='PSXTPPX', n=1149):
    q, r = divmod(n, len(block))
    return q * block.count('P') + block[:r].count('P')


def check(block='PSXTPPX', n=1149):
    s = (block * (n // len(block) + 1))[:n]
    return s.count('P')
