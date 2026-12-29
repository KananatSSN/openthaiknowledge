"""ข้อ 25 — For x > 1 it says 3 < −x, which is false; for x < 1 it says −3 < −x, true. So x < 1.

``check`` tests many numbers."""
PARAMS = {'s': -1}                              # … < sx
ANSWER = '3'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '3' if s == -1 else '5'              # with < x: x > 3 or −3 < x < 1


def check(s=-1):
    G = [j / 4 for j in range(-40, 41) if j != 4]
    S = [x for x in G if 3 * abs(1 - x) / (x - 1) < s * x]
    t = (lambda x: x > 3 or x < 1, lambda x: -3 < x < 1, lambda x: x < 1, lambda x: x < -3)
    return ', '.join(str(i) for i, f in enumerate(t, 1) if [x for x in G if f(x)] == S) or '5'
