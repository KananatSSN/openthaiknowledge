"""ข้อ 11 — 0.123456789101112… (the counting numbers written out): 9 one-digit and 180 two-digit places, so place 2024 is digit
(2024 − 189 − 1) mod 3 = 1 of 100 + 611 = 711, i.e. 1.

The answer is the digit. ``solve`` counts place-value blocks; ``check`` writes the digits out.
"""

PARAMS = {"n": 2024}
ANSWER = 1
VARIANTS = [{"n": 10}, {"n": 15}, {"n": 100000}]


def solve(n=2024):
    length, count, start = 1, 9, 1
    while n > length * count:
        n -= length * count
        length, count, start = length + 1, count * 10, start * 10
    number = start + (n - 1) // length
    return int(str(number)[(n - 1) % length])


def check(n=2024):
    s, v = "", 0
    while len(s) < n:
        v += 1
        s += str(v)
    return int(s[n - 1])
