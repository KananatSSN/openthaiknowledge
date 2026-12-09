"""ข้อ 25 — rgb(31, 128, 255) is #1F80FF: 1 + 15 + 8 + 0 + 15 + 15 = 54.

The answer is the sum of the hex digits. ``solve`` uses ``divmod``; ``check`` formats with Python's hex.
"""

PARAMS = {"rgb": (31, 128, 255)}
ANSWER = 54
VARIANTS = [{"rgb": (0, 0, 0)}, {"rgb": (255, 255, 255)}, {"rgb": (18, 52, 86)}]


def solve(rgb=(31, 128, 255)):
    return sum(sum(divmod(v, 16)) for v in rgb)


def check(rgb=(31, 128, 255)):
    return sum(int(ch, 16) for ch in "".join(format(v, "02x") for v in rgb))
