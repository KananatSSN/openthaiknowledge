"""ข้อ 25 — A ∩ G lies inside N, so it cancels: 199 = 149 + G + 109 − 79 − 97 gives G = 117.

``check`` runs through the regions of the diagram; total is the number of pupils."""
PARAMS = {'total': 199}
ANSWER = 117
VARIANTS = [{'total': 190}]


def solve(total=199):
    return total - 149 - 109 + 79 + 97


def check(total=199):
    values = set()
    for every in range(0, 80):                             # A ∩ G ∩ N; A ∩ G without N is empty
        gn, an = 79 - every, 97 - every
        a, n = 149 - 97, 109 - every - gn - an
        g = total - (every + gn + an + a + n)
        if min(gn, an, a, n, g) >= 0:
            values.add(g + gn + every)
    assert len(values) == 1
    return values.pop()
