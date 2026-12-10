"""ข้อ 17 — 40 − 12 = 28 numbers are even or multiples of 5, so 25 + 9 − 28 = 6 are both: multiples of 10.

The answer is n(E ∩ F). ``check`` tries every possible size of the overlap and keeps the consistent one."""

PARAMS = {'total': 40, 'even': 25, 'five': 9, 'neither': 12}
ANSWER = 6
VARIANTS = [{'neither': 10}, {'total': 50, 'even': 30, 'five': 12}, {'five': 15, 'neither': 3}]


def solve(total=40, even=25, five=9, neither=12):
    return even + five - (total - neither)


def check(total=40, even=25, five=9, neither=12):
    fits = [x for x in range(0, min(even, five) + 1)
            if (even - x) + (five - x) + x + neither == total]
    return fits[0] if len(fits) == 1 else None
