"""ข้อ 3 — c + a = 445 tickets and 120c + 180a = 66,000 baht: c = 235 children, a = 210 adults, so 25 more children (option 4).

The answer is c − a. ``check`` tries every split.
"""

PARAMS = {"n": 445, "total": 66000, "pc": 120, "pa": 180}
ANSWER = 25
VARIANTS = [{"total": 60000}, {"n": 400, "total": 60000}, {"pc": 100, "pa": 200, "total": 60000}]


def solve(n=445, total=66000, pc=120, pa=180):
    a = (total - pc * n) // (pa - pc)
    return (n - a) - a


def check(n=445, total=66000, pc=120, pa=180):
    hits = [c - (n - c) for c in range(n + 1) if pc * c + pa * (n - c) == total]
    return hits[0] if len(hits) == 1 else None
