"""ข้อ 12 — The sum is x + 3. If x ≤ 1 the median is 1 and x = −1; if x ≥ 3 it is 3 and x = 3; between, x + 3 = 2x gives 3 again. The sum is 2.

``check`` tries every whole number."""
import statistics

PARAMS = {'known': (-7, 3, 1, 6), 'times': 2}
ANSWER = 2
VARIANTS = [{'known': (-7, 5, 1, 6)}, {'times': 3}, {'known': (-10, 4, 2, 9)}]


def solve(known=(-7, 3, 1, 6), times=2):
    s, (_, lo, hi, _) = sum(known), sorted(known)
    found = set()
    if times * lo - s <= lo:                      # x at or below the middle pair
        found.add(times * lo - s)
    if times * hi - s >= hi:
        found.add(times * hi - s)
    if s % (times - 1) == 0 and lo <= s // (times - 1) <= hi:
        found.add(s // (times - 1))
    return sum(found)


def check(known=(-7, 3, 1, 6), times=2):
    return sum(x for x in range(-300, 301) if sum(known) + x == times * statistics.median((*known, x)))
