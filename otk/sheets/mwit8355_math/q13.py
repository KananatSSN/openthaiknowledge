"""ข้อ 13 — 0.1223334444…, each n written n times: 45 digits up to 9, then 2n for each n ≥ 10, so N(N + 1) − 45 digits end with N; place 2507
falls 2 digits into the 51s, the digit 1.

The answer is the digit. ``solve`` counts blocks; ``check`` writes the digits out.
"""

PARAMS = {"pos": 2507}
ANSWER = 1
VARIANTS = [{"pos": 45}, {"pos": 46}, {"pos": 10000}]
NOTE = "The pattern is taken to continue past 11 in the same way, as the transcriber did."


def solve(pos=2507):
    n = 0
    while True:
        n += 1
        block = len(str(n)) * n
        if pos <= block:
            return int(str(n)[(pos - 1) % len(str(n))])
        pos -= block


def check(pos=2507):
    s, n = "", 0
    while len(s) < pos:
        n += 1
        s += str(n) * n
    return int(s[pos - 1])
