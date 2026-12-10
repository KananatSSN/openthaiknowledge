"""ข้อ 22 — Tokyo is 2 hours ahead of Bangkok and Paris 6 behind. Leaving at 14.15 Tokyo (12.15 Bangkok), arriving 19.06, leaving
22.26, landing 10.16 Bangkok time: 04.16 in Paris.

The answer is (hour, minute) in Paris. ``solve`` works in Bangkok minutes; ``check`` steps in Tokyo time and converts at the end."""

PARAMS = {'dep': (14, 15), 'legs': ((6, 51), (3, 20), (11, 50)), 'tok': 2, 'par': -6}
ANSWER = (4, 16)
VARIANTS = [{'dep': (9, 0)}, {'par': -5}, {'legs': ((5, 0), (2, 30), (12, 0))}]


def solve(dep=(14, 15), legs=((6, 51), (3, 20), (11, 50)), tok=2, par=-6):
    m = (dep[0] - tok) * 60 + dep[1] + sum(h * 60 + mm for h, mm in legs) + par * 60
    m %= 24 * 60
    return (m // 60, m % 60)


def check(dep=(14, 15), legs=((6, 51), (3, 20), (11, 50)), tok=2, par=-6):
    h, m = dep
    for lh, lm in legs:
        h += lh
        m += lm
        h += m // 60
        m %= 60
    h = (h - tok + par) % 24
    return (h, m)
