"""ข้อ 30 — (x, y) ∈ r⁻¹ means x < y − 2. (5, 7) fails (ก true), (−6, −3) works (ข true), and r ∩ r⁻¹ would need
y < x − 2 and x < y − 2 together, impossible (ค false).

r is y < x − s. ``check`` lists r on a grid of halves, swaps the pairs, and looks."""
PARAMS = {'s': 2, 'p': (5, 7), 'q': (-6, -3)}
ANSWER = 'กข'
VARIANTS = [{'s': 1}, {'s': 3}, {'s': -1}, {'s': 0}]


def solve(s, p, q):
    inverse = lambda x, y: x < y - s
    return ''.join(n for n, t in zip('กขค', (not inverse(*p), inverse(*q), s < 0)) if t)


def check(s, p, q):
    grid = range(-20, 21)                                # halves: −10 … 10
    r = {(x, y) for x in grid for y in grid if y < x - 2 * s}
    inv = {(y, x) for x, y in r}
    twice = lambda t: (2 * t[0], 2 * t[1])
    return ('ก' if twice(p) not in inv else '') + ('ข' if twice(q) in inv else '') + ('ค' if r & inv else '')
