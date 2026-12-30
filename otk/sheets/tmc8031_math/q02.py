"""ข้อ 2 — (123.45 − 23.45)(123.45 + 23.45) = 100 · 146.9 = 14690.

``check`` multiplies whole numbers of hundredths; b is the second number in hundredths."""
PARAMS = {'b': 2345}
ANSWER = 14690
VARIANTS = [{'b': 345}]


def solve(b=2345):
    return (12345 - b) * (12345 + b) // 10000


def check(b=2345):
    return (12345 * 12345 - b * b) / 10000
