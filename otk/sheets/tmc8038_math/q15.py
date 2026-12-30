"""ข้อ 15 — x = 0 gives A + B + C + D = f(0) = 13.

``check`` finds A, B, C, D by repeated division; c is the coefficients of f."""
PARAMS = {'c': (5, -7, 11, 13)}
ANSWER = 13
VARIANTS = [{'c': (2, 1, -4, 6)}]


def solve(c=(5, -7, 11, 13)):
    return c[-1]


def check(c=(5, -7, 11, 13)):
    rest, found = list(c), []
    while rest:
        row = [rest[0]]                                     # division by x + 1
        for v in rest[1:]:
            row.append(v - row[-1])
        found.append(row.pop())
        rest = row
    return sum(found)

