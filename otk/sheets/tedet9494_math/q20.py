"""ข้อ 20 — 6 single, 3 + 3 double, 1 + 1 triple and one of four.

``check`` grows every shape from its corner; d lists the places of the small ones."""
PARAMS = {'d': [(-1, 0), (0, 0), (1, 0), (0, -1), (0, 1), (1, 1)]}
ANSWER = 15
VARIANTS = [{'d': [(-1, 0), (0, 0), (1, 0), (0, -1), (0, 1)]}]


def solve(d=[(-1, 0), (0, 0), (1, 0), (0, -1), (0, 1), (1, 1)]):
    return sum(all((x, y) in d for x in range(a, c + 1) for y in range(b, e + 1)) for a, b in d for c, e in d if a <= c and b <= e)


def check(d=[(-1, 0), (0, 0), (1, 0), (0, -1), (0, 1), (1, 1)]):
    count = 0
    for x, y in d:
        wide = 9
        for h in range(9):
            run = 0
            while (x + run, y + h) in d and run < wide:
                run += 1
            wide = run
            count += wide
    return count

