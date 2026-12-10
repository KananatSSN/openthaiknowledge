"""ข้อ 13 — from 100 to 480: 64 multiples of 6 and 48 of 8, less 16 of 24, gives 96 (ก true); the day before yesterday plus 70 days is the
same weekday, so it was a Friday and today is Sunday, tomorrow Monday (ข false).

The answer is the true statements. ``check`` counts and walks the days."""

PARAMS = {'lo': 100, 'hi': 480, 'a': 6, 'b': 8, 'days': 70}
ANSWER = "ก"
VARIANTS = [{'hi': 500}, {'days': 69}, {'b': 9}]


def solve(lo=100, hi=480, a=6, b=8, days=70):
    import math
    cnt = lambda d: hi // d - (lo - 1) // d
    k1 = cnt(a) + cnt(b) - cnt(math.lcm(a, b)) == 96
    # weekday numbers: 5 = Friday; the day before yesterday = 5 − days (mod 7); tomorrow = that + 3
    k2 = (5 - days + 3) % 7 == 0
    out = ("ก" if k1 else "") + ("ข" if k2 else "")
    return out or "-" 


def check(lo=100, hi=480, a=6, b=8, days=70):
    k1 = sum(1 for n in range(lo, hi + 1) if n % a == 0 or n % b == 0) == 96
    names = ["อาทิตย์", "จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์"]
    k2 = None
    for today in range(7):
        start = (today - 2) % 7
        if (start + days) % 7 == names.index("ศุกร์"):
            k2 = names[(today + 1) % 7] == "อาทิตย์"
    out = ("ก" if k1 else "") + ("ข" if k2 else "")
    return out or "-" 
