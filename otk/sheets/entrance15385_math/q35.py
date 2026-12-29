"""ข้อ 35 — g ∘ f asks (x + 1)⁴ ≠ 1, so x ≠ 0, −2; g asks x ≠ ±1.

``check`` tests halves."""
PARAMS = {'both': True}                         # h = (g ∘ f) + fg; False: only g ∘ f
ANSWER = '4'
VARIANTS = [{'both': False}]


def solve(both=True):
    return '4' if both else 'ไม่มี'


def check(both=True):
    xs = [k / 2 for k in range(-20, 21)]
    got = {x for x in xs if 1 - (x * x + 2 * x + 1) ** 2 != 0 and (not both or 1 - x * x != 0)}
    said = ({x for x in xs if abs(x) != 1}, {x for x in xs if x * (x - 2)}, {x for x in xs if (x * x - 1) * (x - 2)},
            {x for x in xs if x * (x * x - 1) * (x + 2)})
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == got) or 'ไม่มี'
