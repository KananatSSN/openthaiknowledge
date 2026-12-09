"""ข้อ 24 — X = 256³ RGB colours and Y = 16⁶ HEX colours, X + Y = 33,554,432; its thousands, hundreds, tens and units digits are 4, 4, 3, 2:
sum 13.

The answer is the digit sum. ``check`` counts the colours as pairs of base-256 and base-16 strings' lengths, digit by digit.
"""

PARAMS = {"levels": 256, "channels": 3}
ANSWER = 13
VARIANTS = [{"channels": 2}, {"levels": 16}, {"levels": 4096}]


def solve(levels=256, channels=3):
    s = 2 * levels ** channels
    return sum(int(d) for d in str(s % 10000))


def check(levels=256, channels=3):
    X = 1
    for _ in range(channels):
        X *= levels
    hexdigits = len(format(levels - 1, "x"))
    Y = 16 ** (hexdigits * channels)
    s = X + Y
    return (s // 1000) % 10 + (s // 100) % 10 + (s // 10) % 10 + s % 10
