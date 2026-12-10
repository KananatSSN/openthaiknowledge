"""ข้อ 27 — the 8-bit codes of ASCII 0-127 hold b = 7·64 = 448 ones and a = 1024 − 448 = 576 zeros: a/8 + b/16 = 72 + 28 = 100.

The answer is a/8 + b/16. ``solve`` counts by bit position; ``check`` lists the codes.
"""

PARAMS = {"n": 128, "bits": 8}
ANSWER = 100.0
VARIANTS = [{"bits": 7}, {"n": 64}, {"n": 256}]
NOTE = "Codes are taken as 8 bits, as in the table; with 7 bits the answer would be 84."


def solve(n=128, bits=8):
    k = n.bit_length() - 1                        # n = 2**k: each of the k low bits is 1 in half the codes
    ones = k * n // 2
    return (bits * n - ones) / 8 + ones / 16


def check(n=128, bits=8):
    codes = [format(v, f"0{bits}b") for v in range(n)]
    return sum(c.count("0") for c in codes) / 8 + sum(c.count("1") for c in codes) / 16
