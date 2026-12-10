"""ข้อ 27 — five sorted values with median 45 and mode 52 end 52, 52; the mean 43 makes the total 215, so the first two add to 66 and,
6 apart, are 30 and 36: range 52 − 30 = 22.

The answer is the range. ``check`` searches all sorted lists."""

PARAMS = {'mean': 43, 'median': 45, 'mode': 52, 'gap': 6}
ANSWER = 22
VARIANTS = [{'mean': 45}, {'gap': 10}, {'mode': 60, 'mean': 47}]


def solve(mean=43, median=45, mode=52, gap=6):
    rest = 5 * mean - median - 2 * mode
    first = (rest - gap) // 2
    return mode - first


def check(mean=43, median=45, mode=52, gap=6):
    hits = set()
    for a in range(0, median + 1):
        b = a + gap
        if b > median:
            break
        if a + b + median + 2 * mode == 5 * mean and b != a and b != median:
            hits.add(mode - a)
    return hits.pop() if len(hits) == 1 else None
