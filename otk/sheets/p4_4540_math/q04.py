"""ข้อ 4 — a year and a half, at 52 weeks a year, is 78 weeks (option 2).

The stem does not say how many weeks make a year; the solver uses the school convention of 52, as the key does. The answer is years × 52 (years in halves). ``check`` adds half-years of 26 weeks."""

PARAMS = {'halves': 3}
ANSWER = 78
VARIANTS = [{'halves': 2}, {'halves': 5}, {'halves': 4}]


def solve(halves=3):
    return halves * 52 // 2


def check(halves=3):
    return sum(26 for _ in range(halves))
