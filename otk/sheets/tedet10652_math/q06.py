"""ข้อ 6 — The missing boxes are two on top and two below the right one. The answer is the option number.

``check`` drops the turned block; o lists the turns, clockwise positive, w the picture."""
PARAMS = {'o': [90, 180, 270, -90, -270], 'w': ('#.........', '##........', '####......', '########..', '#########.', '#########.', '#####.####')}
ANSWER = 2
VARIANTS = [{'o': [180, 270, -90, -270, 90], 'w': ('#.........', '##........', '####......', '########..', '#########.', '#########.', '#####.####')}]


def solve(o=[90, 180, 270, -90, -270], w=('#.........', '##........', '####......', '########..', '#########.', '#########.', '#####.####')):
    gaps = {(x, y) for y in (3, 4, 5) for x, c in enumerate(w[y]) if c == '.'}
    u, v = min(x for x, _ in gaps), min(y for _, y in gaps)
    goal = {(x - u, y - v) for x, y in gaps}


    def turned(angle):
        s = {(0, 0), (0, 1), (0, 2), (1, 2)}
        for _ in range(angle // 90 % 4):
            s = {(-y, x) for x, y in s}
        a, b = min(x for x, _ in s), min(y for _, y in s)
        return {(x - a, y - b) for x, y in s}


    good = [k for k, t in enumerate(o, 1) if turned(t) == goal]
    assert len(good) == 1
    return good[0]


def check(o=[90, 180, 270, -90, -270], w=('#.........', '##........', '####......', '########..', '#########.', '#########.', '#####.####')):
    def rows_gone(angle):
        block = ('#.', '#.', '##')
        for _ in range(angle % 360 // 90):
            block = tuple(''.join(r[k] for r in reversed(block)) for k in range(len(block[0])))
        best = 0
        for left in range(11 - len(block[0])):
            # height by height until something is in the way
            for top in range(-4, 9):
                spots = [(left + x, top + y) for y, r in enumerate(block) for x, c in enumerate(r) if c == '#']
                if any(y + 1 > 6 or (y >= -1 and w[y + 1][x] == '#') for x, y in spots):
                    break
            full = sum(all(c == '#' or (x, y) in spots for x, c in enumerate(r)) for y, r in enumerate(w))
            best = max(best, full)
        return best


    return next(k for k, t in enumerate(o, 1) if rows_gone(t) == 3)

