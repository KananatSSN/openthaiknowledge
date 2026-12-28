"""ข้อ 42 — The tower is worked from the top: 2^(2^4) = 2^16; the answer is the exponent of 2.

The tower has ``height`` twos. ``check`` counts bits of the full number."""

PARAMS = {'height': 4}
ANSWER = 16
VARIANTS = [{'height': 3}, {'height': 2}, {'height': 5}]


def solve(height=4):
    e = 1
    for _ in range(height - 1):
        e = 2 ** e
    return e


def check(height=4):
    value = 2
    for _ in range(height - 1):
        value = 1 << value
    return value.bit_length() - 1
