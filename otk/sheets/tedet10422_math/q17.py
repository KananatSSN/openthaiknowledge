"""ข้อ 17 — The die behind has 1 on its right, so the last one 1 on its left.

``check`` goes through all positions of a die; f is the number on the front and t the one on top."""
PARAMS = {'f': 4, 't': 5}
ANSWER = 6
VARIANTS = [{'f': 4, 't': 1}]


def solve(f=4, t=5):
    def right(top, front):
        # the example has 1 on top, 3 in front and 2 on the right; around the front and its opposite the order is fixed
        ring = {3: (1, 2, 6, 5), 4: (1, 5, 6, 2)}[front]
        return ring[(ring.index(top) + 1) % 4]


    # the back of the first die touches the front of the second
    return 7 - right(t, 7 - f)


def check(f=4, t=5):
    # top, bottom, front, back, right, left
    seen, todo = set(), [(1, 6, 3, 4, 2, 5)]
    while todo:
        a, b, c, d, e, g = p = todo.pop()
        if p not in seen:
            seen.add(p)
            todo += [(c, d, b, a, e, g), (a, b, e, g, d, c)]
    assert len(seen) == 24
    second = {p for p in seen if p[2] == 7 - f and p[0] == t}
    third = {p[4] for p in seen for r in second if p[5] == r[4]}
    return third.pop() if len(third) == 1 else None

