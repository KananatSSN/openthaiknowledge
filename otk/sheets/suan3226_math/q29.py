"""ข้อ 29 — the wetland grows only from 2556 to 2557; it falls in every later year (option 1).

The answer is the option for the rising year. ``check`` compares signs of the year-on-year change."""

PARAMS = {'vals': (102119538, 102305400, 102240983, 102174805, 102156351)}
ANSWER = 1
VARIANTS = [{'vals': (5, 4, 6, 3, 2)}, {'vals': (5, 4, 3, 2, 8)}, {'vals': (1, 2, 3, 2, 1)}]


def solve(vals=(102119538, 102305400, 102240983, 102174805, 102156351)):
    sts = [b > a for a, b in zip(vals, vals[1:])]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(vals=(102119538, 102305400, 102240983, 102174805, 102156351)):
    sts = [(b - a) // max(1, abs(b - a)) == 1 if b != a else False for a, b in zip(vals, vals[1:])]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
