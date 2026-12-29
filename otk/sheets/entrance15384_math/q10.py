"""ข้อ 10 — r⁻¹ is x² = 16y: any x, y ≥ 0, and the Y axis is its axis.

``check`` tests points of r⁻¹."""
PARAMS = {'swap': False}                        # True: the statements read for r itself
ANSWER = '4'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    return '2, 3' if swap else '4'


def check(swap=False):
    pts = {(t, t * t / 16) for t in range(-32, 33)}
    if swap:
        pts = {(y, x) for x, y in pts}
    truth = (all(abs(x - 4 * max(y, 0) ** 0.5) < 1e-9 for x, y in pts),
             all((x, -y) in pts for x, y in pts), min(y for _, y in pts) < 0, min(x for x, _ in pts) < 0)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t)
