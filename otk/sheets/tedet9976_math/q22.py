"""ข้อ 22 — The lamps a, b, j, d, h and k light up again and again. The answer is the option number.

``check`` follows all steps; n is the number of the lamp."""
PARAMS = {'n': 100}
ANSWER = 2
VARIANTS = [{'n': 101}]


def solve(n=100):
    go = {'a': 'b', 'b': 'j', 'j': 'd', 'd': 'h', 'h': 'k', 'k': 'a'}
    ring = ['a']
    while go[ring[-1]] != 'a':
        ring.append(go[ring[-1]])
    return 'adhkl'.index(ring[(n - 1) % len(ring)]) + 1


def check(n=100):
    steps = [(0, 1), (2, 0), (2, 0), (1, 0), (0, 3), (1, -1), (-1, -1), (1, -1), (0, 3), (-2, 2), (-2, -2), (-2, -2)]
    r = c = 0
    for _ in range(n - 1):
        a, b = steps[4 * r + c]
        r, c = r + a, c + b
    return {0: 1, 3: 2, 7: 3, 10: 4, 11: 5}[4 * r + c]

