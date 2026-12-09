"""ข้อ 3 — sorted data 12, 15, a, 25, 28, 31, 35, b with b = 2a and range 24: b = 36, a = 18, mean 200/8 = 25.

The answer is the mean. ``check`` tries every whole a and keeps those that keep the order and the range.
"""

PARAMS = {"R": 24}
ANSWER = 25.0
VARIANTS = [{"R": 26}, {"R": 30}, {"R": 36}]
NOTE = "The measure word is hard to read; read as the range (ค่าพิสัย), as the transcriber did."
DATA = (12, 15, 25, 28, 31, 35)


def solve(R=24):
    b = 12 + R
    a = b / 2
    return (sum(DATA) + a + b) / 8


def check(R=24):
    for a in range(15, 26):
        data = sorted(DATA + (a, 2 * a))
        if data[-1] == 2 * a and data[-1] - data[0] == R and data[2] == a:
            return sum(data) / 8
    return None
