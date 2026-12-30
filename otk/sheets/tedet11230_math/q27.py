"""ข้อ 27 — A cut just behind the start of a face needs 2 + 3 + 2 + 3 more after 3 cm.

``check`` slides the piece; f is the diameter 3."""
PARAMS = {'f': 3}
ANSWER = 13
VARIANTS = [{'f': 4}]


def solve(f=3):
    return f + 2 * (2 + f)


def check(f=3):
    def enough(length):                          # in tenths, for every place of the cut
        for start in range(10 * (f + 2)):
            faces = [(k * 10 * (f + 2), k * 10 * (f + 2) + 10 * f) for k in range(30)]
            if sum(start <= a and b <= start + length for a, b in faces) < 2:
                return False
        return True
    n = 1
    while not enough(10 * n):
        n += 1
    return n

