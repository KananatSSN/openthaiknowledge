"""ข้อ 22 — All lines lie under A after folding. The answer is the option number.

``check`` mirrors every sheet as often as it is folded; o lists the lines of the options on a sheet of 2 by 2."""
PARAMS = {'o': [[(0, 1, 2, 1), (1, 1, 1, 2), (0, 2, 1, 0)], [(1, 0, 1, 2), (1, 1, 0, 1), (0, 2, 1, 0)], [(1, 0, 1, 2), (1, 1, 0, 1)], [(1, 0, 1, 2), (1, 1, 2, 1), (0, 0, 1, 2)], [(1, 0, 1, 2), (1, 1, 0, 1), (1, 2, 2, 0)]]}
ANSWER = 5
VARIANTS = [{'o': [[(1, 0, 1, 2), (1, 1, 0, 1), (0, 2, 1, 0)], [(1, 0, 1, 2), (1, 1, 0, 1)], [(1, 0, 1, 2), (1, 1, 2, 1), (0, 0, 1, 2)], [(1, 0, 1, 2), (1, 1, 0, 1), (1, 2, 2, 0)], [(0, 1, 2, 1), (1, 1, 1, 2), (0, 2, 1, 0)]]}]


def solve(o=[[(0, 1, 2, 1), (1, 1, 1, 2), (0, 2, 1, 0)], [(1, 0, 1, 2), (1, 1, 0, 1), (0, 2, 1, 0)], [(1, 0, 1, 2), (1, 1, 0, 1)], [(1, 0, 1, 2), (1, 1, 2, 1), (0, 0, 1, 2)], [(1, 0, 1, 2), (1, 1, 0, 1), (1, 2, 2, 0)]]):
    # A is 0 to 2 both ways; sheet 3 above it, sheet 2 to the left of sheet 3, sheet 1 above sheet 2
    def cells(lines):
        out = set()
        for a, b, c, d in lines:
            n = 4 * max(abs(c - a), abs(d - b))
            out |= {(a + (c - a) * k / n, b + (d - b) * k / n) for k in range(n + 1)}
        return out


    one = [(-2, 4, -1, 6)]
    two = [(-1, 3, 0, 3), (-1, 3, -1, 2)]
    three = [(1, 2, 1, 4)]
    one = [(a, 8 - b, c, 8 - d) for a, b, c, d in one]
    two = [(-a, b, -c, d) for a, b, c, d in one + two]
    all_lines = [(a, 4 - b, c, 4 - d) for a, b, c, d in two + three]
    return next(k for k, x in enumerate(o, 1) if cells(x) == cells(all_lines))


def check(o=[[(0, 1, 2, 1), (1, 1, 1, 2), (0, 2, 1, 0)], [(1, 0, 1, 2), (1, 1, 0, 1), (0, 2, 1, 0)], [(1, 0, 1, 2), (1, 1, 0, 1)], [(1, 0, 1, 2), (1, 1, 2, 1), (0, 0, 1, 2)], [(1, 0, 1, 2), (1, 1, 0, 1), (1, 2, 2, 0)]]):
    def mark(a, b, c, d):
        return frozenset(((a, b), (c, d)))


    # inside each sheet: a fold up or down turns y into 2 − y, a fold sideways x into 2 − x
    goal = {mark(1, 2, 1, 0)}
    goal |= {mark(2 - a, 2 - b, 2 - c, 2 - d) for a, b, c, d in ((1, 1, 2, 1), (1, 1, 1, 0))}
    goal.add(mark(2 - 0, 0, 2 - 1, 2))
    # a line through the middle covers its halves
    whole = mark(1, 0, 1, 2)
    goal -= {mark(1, 1, 1, 2)} if whole in goal else set()
    return next(k for k, x in enumerate(o, 1) if {mark(*t) for t in x} == goal)

