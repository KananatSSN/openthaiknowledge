"""ข้อ 8 — the chart is cumulative; month-to-month deposits after January are 160, 90, 550, 101, 116, 185, 199, 171, 20, 708, 60, so
a − b = 708 − 20 = 688 (the only reading that gives a choice).

The answer is a − b. ``check`` rebuilds the running totals from candidate deposits."""

PARAMS = {'totals': (1200, 1360, 1450, 2000, 2101, 2217, 2402, 2601, 2772, 2792, 3500, 3560)}
ANSWER = 688
VARIANTS = [{'totals': (1200, 1300, 1450, 2000, 2101, 2217, 2402, 2601, 2772, 2792, 3500, 3560)}, {'totals': (100, 300, 600, 1000)}, {'totals': (500, 510, 900, 905, 1500)}]
NOTE = "January's 1200 is taken as the starting balance; counting it as a deposit gives 1180, which is not a choice."


def solve(totals=(1200, 1360, 1450, 2000, 2101, 2217, 2402, 2601, 2772, 2792, 3500, 3560)):
    d = [b - a for a, b in zip(totals, totals[1:])]
    return max(d) - min(d)


def check(totals=(1200, 1360, 1450, 2000, 2101, 2217, 2402, 2601, 2772, 2792, 3500, 3560)):
    deps = []
    run = totals[0]
    for t in totals[1:]:
        x = 0
        while run + x < t:
            x += 1
        deps.append(x)
        run += x
    return max(deps) - min(deps)
