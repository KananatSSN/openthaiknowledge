"""ข้อ 19 — the bucket (5.2 l) holds 1.5 litres more than the can (3.7 l) (option 4).

The answer is (the larger, the difference in litres). ``check`` works in millilitres."""

PARAMS = {'bucket': 5.2, 'can': 3.7}
ANSWER = ("ถัง", 1.5)
VARIANTS = [{'can': 2.4}, {'bucket': 3.1}, {'bucket': 1.05, 'can': 4.3}]


def solve(bucket=5.2, can=3.7):
    from fractions import Fraction
    d = Fraction(str(bucket)) - Fraction(str(can))
    who = 'ถัง' if d > 0 else 'กระป๋อง'
    d = abs(d)
    return (who, int(d) if d.denominator == 1 else float(d))


def check(bucket=5.2, can=3.7):
    a, b = round(bucket * 1000), round(can * 1000)
    d = abs(a - b)
    return ('ถัง' if a > b else 'กระป๋อง', d // 1000 if d % 1000 == 0 else d / 1000)
