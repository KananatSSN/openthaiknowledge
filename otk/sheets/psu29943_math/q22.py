"""ข้อ 22 — after 99 unit steps the sloth can be at (x, y) only if |x| + |y| ≤ 99 and x + y is odd; (−12, 34) has an even sum, so it is
out of reach (option 1).

The answer is the unreachable option. ``solve`` uses distance and parity; ``check`` tries to build a 99-step walk to each point."""

PARAMS = {'days': 99, 'pts': ((-12, 34), (-23, 34), (-34, 35), (-44, 35), (-51, 36))}
ANSWER = 1
VARIANTS = [{'days': 100}, {'pts': ((-12, 33), (-23, 34), (-34, 35), (-44, 36), (-51, 36))}, {'days': 70}]


def solve(days=99, pts=((-12, 34), (-23, 34), (-34, 35), (-44, 35), (-51, 36))):
    bad = [i + 1 for i, (x, y) in enumerate(pts) if abs(x) + abs(y) > days or (x + y - days) % 2]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else None)


def check(days=99, pts=((-12, 34), (-23, 34), (-34, 35), (-44, 35), (-51, 36))):
    bad = []
    for i, (x, y) in enumerate(pts):
        px, py, left = 0, 0, days
        while (px, py) != (x, y) and left:
            if px != x:
                px += 1 if x > px else -1
            else:
                py += 1 if y > py else -1
            left -= 1
        while left >= 2:
            px += 1
            px -= 1
            left -= 2
        if (px, py) != (x, y) or left:
            bad.append(i + 1)
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else None)
