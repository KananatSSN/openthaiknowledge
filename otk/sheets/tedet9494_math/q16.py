"""ข้อ 16 — The triangles at the tips x and y without a letter give b + c = 180 + x and f + g = 180 + y.

``check`` measures the angles in a drawing; w lists the angles."""
from math import atan2, degrees

PARAMS = {'w': 'abcdefgh'}
ANSWER = 720
VARIANTS = [{'w': 'adehxy'}]


def solve(w='abcdefgh'):
    n = {k: w.count(k) for k in 'adehxy'}
    total = 0
    for pair, other in (('bc', 'x'), ('fg', 'y')):
        if set(pair) <= set(w):
            total += 180
            n[other] += 1
    # the two large triangles
    assert n['a'] == n['d'] == n['y'] and n['e'] == n['h'] == n['x']
    return total + 180 * (n['a'] + n['e'])


def check(w='abcdefgh'):
    tip = {'a': (1227, -847), 'd': (1113, -1098), 'y': (1388, -1124), 'x': (1110, -911), 'h': (1352, -915), 'e': (1225, -1181)}


    def cross(p, r, s, t):
        a, b, c, d = r[0] - p[0], r[1] - p[1], t[0] - s[0], t[1] - s[1]
        k = ((s[0] - p[0]) * d - (s[1] - p[1]) * c) / (a * d - b * c)
        return p[0] + k * a, p[1] + k * b


    def between(at, p, r):
        turn = degrees(atan2(p[1] - at[1], p[0] - at[0]) - atan2(r[1] - at[1], r[0] - at[0])) % 360
        return min(turn, 360 - turn)


    size = {k: between(tip[k], tip[u], tip[v]) for k, u, v in ('ady', 'day', 'yad', 'exh', 'hxe', 'xeh')}
    b, c = cross(tip['a'], tip['d'], tip['x'], tip['h']), cross(tip['a'], tip['d'], tip['x'], tip['e'])
    f, g = cross(tip['d'], tip['y'], tip['e'], tip['h']), cross(tip['a'], tip['y'], tip['e'], tip['h'])
    size |= {'b': between(b, tip['d'], tip['h']), 'c': between(c, tip['a'], tip['e']), 'f': between(f, tip['d'], tip['h']), 'g': between(g, tip['a'], tip['e'])}
    return round(sum(size[k] for k in w), 6)

