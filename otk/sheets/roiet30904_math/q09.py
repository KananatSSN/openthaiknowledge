"""ข้อ 9 — A gives B and C as much as each has (doubling them); after, A has 30 and C 120, so C had 60 and A 60 + 135 = 195, giving away
165 = b + 60: b = 105, and B ends with 210.

The answer is B's final money. ``check`` tries every starting b."""

PARAMS = {'lead': 135, 'a_end': 30, 'c_end': 120}
ANSWER = 210
VARIANTS = [{'lead': 200}, {'a_end': 10}, {'c_end': 100}]


def solve(lead=135, a_end=30, c_end=120):
    c0 = c_end // 2
    a0 = c0 + lead
    b0 = a0 - a_end - c0
    return 2 * b0


def check(lead=135, a_end=30, c_end=120):
    c0 = c_end // 2
    a0 = c0 + lead
    for b0 in range(0, 10 ** 5):
        if a0 - b0 - c0 == a_end:
            return 2 * b0
    return None
