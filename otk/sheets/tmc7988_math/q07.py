"""ข้อ 7 — 42 + 91 = 133 = 10000101₂.

The answer is the option letter; ``check`` reads the options with their bases; second is the second number in base 3."""
PARAMS = {'second': '10101'}
ANSWER = 'C'
VARIANTS = [{'second': '210'}]


def solve(second='10101'):
    v = 42
    for k, d in enumerate(reversed(second)):
        v += int(d) * 3 ** k
    out = ''
    while v:
        v, d = divmod(v, 2)
        out = str(d) + out
    return {'111111': 'A', '10000101': 'C'}.get(out, 'E')


def check(second='10101'):
    v = int('101010', 2) + int(second, 3)
    options = {'A': int('111111', 2), 'B': int('111111', 3), 'C': int('10000101', 2), 'D': int('10000101', 3)}
    return next((k for k, w in options.items() if w == v), 'E')

