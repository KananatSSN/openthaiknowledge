"""ข้อ 19 — 2 is even and cannot be in a corner. The answer is the option number.

``check`` writes all fillings; o gives the box of each number, counted from 0."""
PARAMS = {'o': [{2: 1, 7: 4}, {2: 2, 6: 6}, {1: 6, 9: 8}, {4: 3, 8: 5}, {9: 2, 5: 6}]}
ANSWER = 2
VARIANTS = [{'o': [{2: 2, 6: 6}, {1: 6, 9: 8}, {4: 3, 8: 5}, {9: 2, 5: 6}, {2: 1, 7: 4}]}]


def solve(o=[{2: 1, 7: 4}, {2: 2, 6: 6}, {1: 6, 9: 8}, {4: 3, 8: 5}, {9: 2, 5: 6}]):
    def fits(way, given):
        n = len(way)
        if n == 9:
            return True
        for box in range(9):
            if box in way or (way and abs(box // 3 - way[-1] // 3) + abs(box % 3 - way[-1] % 3) != 1):
                continue
            if given.get(n + 1, box) == box and (box not in given.values() or given.get(n + 1) == box) and fits([*way, box], given):
                return True
        return False


    bad = [k for k, given in enumerate(o, 1) if not fits([], given)]
    assert len(bad) == 1
    return bad[0]


def check(o=[{2: 1, 7: 4}, {2: 2, 6: 6}, {1: 6, 9: 8}, {4: 3, 8: 5}, {9: 2, 5: 6}]):
    near = {0: (1, 3), 1: (0, 2, 4), 2: (1, 5), 3: (0, 4, 6), 4: (1, 3, 5, 7), 5: (2, 4, 8), 6: (3, 7), 7: (4, 6, 8), 8: (5, 7)}
    ways = [(k,) for k in range(9)]
    for _ in range(8):
        ways = [(*w, k) for w in ways for k in near[w[-1]] if k not in w]
    bad = [k for k, t in enumerate(o, 1) if not any(all(w[n - 1] == box for n, box in t.items()) for w in ways)]
    return bad[0] if len(bad) == 1 else None

