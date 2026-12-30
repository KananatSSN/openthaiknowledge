"""ข้อ 10 — Two to the right and two down, but two to the left. The answer is the option number.

``check`` walks with coordinates; o lists the options, with U up, D down, L left, R right."""
PARAMS = {'o': ['ULRDRDRD', 'RRDDLRUD', 'LDRDRURD', 'LLURDDLU', 'RUDLDRRD']}
ANSWER = 4
VARIANTS = [{'o': ['RRDDLRUD', 'LDRDRURD', 'LLURDDLU', 'RUDLDRRD', 'ULRDRDRD']}]


def solve(o=['ULRDRDRD', 'RRDDLRUD', 'LDRDRURD', 'LLURDDLU', 'RUDLDRRD']):
    ends = [(t.count('R') - t.count('L'), t.count('U') - t.count('D')) for t in o]
    return next(k for k, e in enumerate(ends, 1) if ends.count(e) == 1)


def check(o=['ULRDRDRD', 'RRDDLRUD', 'LDRDRURD', 'LLURDDLU', 'RUDLDRRD']):
    ends = {}
    for k, t in enumerate(o, 1):
        x = y = 0
        for step in t:
            a, b = {'U': (0, 1), 'D': (0, -1), 'L': (-1, 0), 'R': (1, 0)}[step]
            x, y = x + a, y + b
        ends.setdefault((x, y), []).append(k)
    return next(v[0] for v in ends.values() if len(v) == 1)

