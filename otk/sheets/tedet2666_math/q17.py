"""ข้อ 17 — 2 + 0 + 0 + 1 + 3 + 1 + 2 + 0 + 3 + 2.

``check`` walks with compass directions; p is the program, R and L are turns."""
PARAMS = {'p': '5R3L1R2R5L2L4L1R3R3'}
ANSWER = 14
VARIANTS = [{'p': '5R3L1R2R5L2L4L1R3R2'}]


# acorns by row and column
ACORNS = {(1, 2): 1, (1, 5): 1, (2, 6): 2, (2, 9): 2, (3, 4): 1, (4, 2): 2, (4, 8): 1, (4, 10): 2, (5, 6): 1, (6, 1): 1, (6, 5): 2,
          (7, 6): 1, (7, 8): 2, (8, 1): 1, (8, 3): 2, (9, 5): 1, (9, 7): 1, (10, 2): 2, (10, 8): 2}


def solve(p='5R3L1R2R5L2L4L1R3R3'):
    row, col, dr, dc = 1, 0, 0, 1
    found = 0
    for x in p:
        if x == 'R':
            dr, dc = dc, -dr
        elif x == 'L':
            dr, dc = -dc, dr
        else:
            for _ in range(int(x)):
                row, col = row + dr, col + dc
                found += ACORNS.get((row, col), 0)
    return found


def check(p='5R3L1R2R5L2L4L1R3R3'):
    place, way, seen = complex(0, -1), 1, []
    for x in p.replace('R', ' R ').replace('L', ' L ').split():
        if x in 'RL':
            way *= -1j if x == 'R' else 1j
        else:
            seen += [place + way * k for k in range(1, int(x) + 1)]
            place = seen[-1]
    assert len(set(seen)) == len(seen)
    return sum(v for (r, c), v in ACORNS.items() if complex(c, -r) in seen)

