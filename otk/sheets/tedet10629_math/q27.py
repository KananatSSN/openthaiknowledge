"""ข้อ 27 — 12, 3, 5 and 9.

``check`` folds the paper with places; n is the table."""
PARAMS = {'n': ((12, 10, 3, 7), (8, 1, 4, 11), (5, 14, 9, 6), (13, 16, 2, 15))}
ANSWER = 29
VARIANTS = [{'n': ((12, 10, 3, 7), (8, 1, 4, 11), (6, 14, 9, 5), (13, 16, 2, 15))}]


def solve(n=((12, 10, 3, 7), (8, 1, 4, 11), (5, 14, 9, 6), (13, 16, 2, 15))):
    return sum(n[r][c] for r in (0, 2) for c in (0, 2))


def check(n=((12, 10, 3, 7), (8, 1, 4, 11), (5, 14, 9, 6), (13, 16, 2, 15))):
    def fold(x, size):
        # the side goes to half its length twice
        while size > 1:
            size /= 2
            if x > size:
                x = 2 * size - x
        return x


    total = 0
    for r in range(4):
        for c in range(4):
            # a hole in the upper left of the box
            if fold(r + 0.25, 4) == fold(c + 0.25, 4) == 0.25:
                total += n[r][c]
    return total

