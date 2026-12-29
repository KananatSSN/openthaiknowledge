"""ข้อ 45 — y = x always works, so 3 is true, and 2 and 5 are false. x = 0, y = 1 is against 1, and no x suits every y in 4.

``check`` tests all pairs."""
PARAMS = {'universe': (-1, 0, 1)}
ANSWER = '3'
VARIANTS = [{'universe': (-1, 0)}]


def solve(universe=(-1, 0, 1)):
    # x² − y = y² − x  ⇔  (x − y)(x + y + 1) = 0
    e = {(x, y): (x - y) * (x + y + 1) == 0 for x in universe for y in universe}
    t = [all(e.values()), not any(e.values())]
    t += [True, any(all(e[x, y] for y in universe) for x in universe), False]
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)


def check(universe=(-1, 0, 1)):
    R = universe

    def eq(x, y):
        return x * x - y == y * y - x
    t = (all(eq(x, y) for x in R for y in R), all(not eq(x, y) for x in R for y in R), all(any(eq(x, y) for y in R) for x in R),
         any(all(eq(x, y) for y in R) for x in R), any(all(not eq(x, y) for y in R) for x in R))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
