"""ข้อ 7 — A is |x/(1 − x)| ≥ 1, x ≥ ½ and x ≠ 1; B′ = (−1, 1): together all of (−1, ∞) but 1.

``check`` tests sixteenths."""
PARAMS = {'closed': True}                       # g(x) = √(x² − 1); False: 1/√(x² − 1)
ANSWER = '4'
VARIANTS = [{'closed': False}]


def solve(closed=True):
    return '4' if closed else 'ไม่มี'           # B′ then takes in 1 and −1


def check(closed=True):
    def in_g(x):
        return x * x > 1 or (closed and x * x == 1)
    xs = [k / 16 for k in range(-160, 161)]
    got = {x for x in xs if (x != 1 and in_g(x / (1 - x))) or not in_g(x)}
    said = ({x for x in xs if abs(x) != 1}, {x for x in xs if x > -1}, {x for x in xs if x > 0.5 and x != 1},
            {x for x in xs if x > -1 and x != 1})
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == got) or 'ไม่มี'
