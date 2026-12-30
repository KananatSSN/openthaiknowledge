"""ข้อ 28 — 91 − 3 · 4 − 6 · 3.

``check`` lays the rings down one by one; r is the order of the rings (B large, s small)."""
PARAMS = {'r': 'BBsBBsBBsB'}
ANSWER = 61
VARIANTS = [{'r': 'BBsBBsBB'}]


def solve(r='BBsBBsBBsB'):
    size, thick = {'B': 10, 's': 7}, {'B': 2, 's': 1}
    return sum(size[x] for x in r) - sum(thick[x] + thick[y] for x, y in zip(r, r[1:]))


def check(r='BBsBBsBBsB'):
    wide, thick = {'B': 10, 's': 7}, {'B': 2, 's': 1}
    end = wide[r[0]]
    for x, y in zip(r, r[1:]):
        inside = end - thick[x]            # the next ring pulls on the inner edge
        end = inside - thick[y] + wide[y]
    return end

