"""ข้อ 14 — f′(x) = (x − 2)(x − 4): up to 2, down to 4, then up.

``check`` follows the values through the six hours."""
PARAMS = {'s': 1}                               # f, or −f
ANSWER = '2'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '2' if s > 0 else '1'


def check(s=1):
    def f(x):
        return s * (x ** 3 / 3 - 3 * x * x + 8 * x)
    way = []
    for k in range(3):
        v = [f(2 * k + j / 50) for j in range(101)]
        way.append(1 if all(a < b for a, b in zip(v, v[1:])) else -1 if all(a > b for a, b in zip(v, v[1:])) else 0)
    return {(-1, 1, -1): '1', (1, -1, 1): '2', (-1, 1, 1): '3', (1, -1, -1): '4'}.get(tuple(way), '5')
