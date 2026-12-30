"""ข้อ 23 — The highest point is h(2) = 68, not 80, and h(8) ≠ 0: only statement 2 holds, which no option says.

``check`` tabulates the height; s is the starting height 4."""
PARAMS = {'s': 4}
ANSWER = '2'
VARIANTS = [{'s': 16}]


def solve(s=4):
    return ', '.join(k for k, ok in (('1', 64 + s == 80), ('2', True), ('3', 512 == s)) if ok)


def check(s=4):
    t = [k / 32 for k in range(0, 321)]
    h = [-16 * v * v + 64 * v + s for v in t]
    top = max(h)
    return ', '.join(k for k, ok in (('1', top == 80), ('2', t[h.index(top)] == 2), ('3', h[t.index(8)] == 0)) if ok)
