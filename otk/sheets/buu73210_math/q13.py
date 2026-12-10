"""ข้อ 13 — ยืม 14,000 บาท 10 ม.ค. – 20 ส.ค. 2560 (ค.ศ. 2017): exact time 222 days, ordinary interest (360-day year) 15%:
14,000(1 + 0.15 × 222/360) = 15,295 บาท.

The answer is 15,295. ``solve`` adds the month lengths; ``check`` counts days with the days-from-civil ordinal formula."""


PARAMS = {"p": 14000.0, "r": 0.15, "end_month": 8, "end_day": 20}
ANSWER = 15295.0
VARIANTS = [{"end_month": 3, "end_day": 10}, {"r": 0.12}, {"end_month": 12, "end_day": 31}]
TOL = 1e-6


def _ordinal(y, m, d):
    """Days since a fixed epoch (proleptic Gregorian, March-based year)."""
    y -= m <= 2
    era = y // 400
    yoe = y - era * 400
    doy = (153 * (m + (-3 if m > 2 else 9)) + 2) // 5 + d - 1
    return era * 146097 + yoe * 365 + yoe // 4 - yoe // 100 + doy


def solve(p=14000.0, r=0.15, end_month=8, end_day=20):
    months = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)   # 2017 is not a leap year
    days = months[0] - 10 + sum(months[1:end_month - 1]) + end_day
    return p * (1 + r * days / 360)


def check(p=14000.0, r=0.15, end_month=8, end_day=20):
    days = _ordinal(2017, end_month, end_day) - _ordinal(2017, 1, 10)
    return p + p * r * days / 360
