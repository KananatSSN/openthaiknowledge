"""ข้อ 110 — Q₁ = 20.5 + 10 · 4/8 = 25.5 and Q₃ = 40.5 + 10 · 4/10 = 44.5: half the difference is 9.5.

``check`` reads the quartiles off the ogive from the top; top is the frequency of 51–60, taken from 41–50."""
PARAMS = {'top': 4}
ANSWER = 9.5
VARIANTS = [{'top': 6}]


def solve(top=4):
    q1 = 20.5 + 10 * (10 - 6) / 8
    q3 = 40.5 + 10 * (30 - 26) / (14 - top)
    return (q3 - q1) / 2


def check(top=4):
    # marks above each class limit
    ogive = [(60.5, 0), (50.5, top), (40.5, 14), (30.5, 26), (20.5, 34), (10.5, 40)]

    def mark(above):
        for (x1, c1), (x0, c0) in zip(ogive, ogive[1:]):
            if c1 <= above <= c0:
                return x1 - (above - c1) / (c0 - c1) * (x1 - x0)
        raise ValueError(above)
    return (mark(40 / 4) - mark(3 * 40 / 4)) / 2
