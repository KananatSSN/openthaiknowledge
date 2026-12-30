"""ข้อ 2 — Two in the square and six in the flower.

``check`` turns the parts of each figure into marks around a circle and tries every mirror line; n is the number of petals."""
PARAMS = {'n': 6}
ANSWER = 8
VARIANTS = [{'n': 8}]


def solve(n=6):
    return 2 + n


def check(n=6):
    def axes(marks):
        size = len(marks)
        return sum(all(marks[(t - k) % size] == marks[k] for k in range(size)) for t in range(size))
    return axes(['round', 'side', 'cut', 'side'] * 2) + axes(['petal', 'gap'] * n)

