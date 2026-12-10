"""ข้อ 25 — 31 × month + 12 × day = 213 gives month 3, day 10: 10th March (option 3).

The answer is (month, day). ``solve`` solves for the day for each month; ``check`` tries every real date."""

PARAMS = {'m': 31, 'd': 12, 'total': 213}
ANSWER = (3, 10)
VARIANTS = [{'total': 389}, {'total': 146}, {'total': 167}]


def solve(m=31, d=12, total=213):
    out = [(mo, (total - m * mo) // d) for mo in range(1, 13) if (total - m * mo) % d == 0 and 1 <= (total - m * mo) // d <= 31]
    return out[0] if len(out) == 1 else None


def check(m=31, d=12, total=213):
    days = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    hits = [(mo, dy) for mo in range(1, 13) for dy in range(1, days[mo - 1] + 1) if m * mo + d * dy == total]
    return hits[0] if len(hits) == 1 else None
