"""ข้อ 24 — M, W, I, T in 8-bit ASCII are 01001101, 01010111, 01001001, 01010100: 4 + 5 + 3 + 3 = 15 ones.

The answer is the count of 1s. ``solve`` formats in binary; ``check`` halves each code.
"""

PARAMS = {"word": "MWIT"}
ANSWER = 15
VARIANTS = [{"word": "A"}, {"word": "KVIS"}, {"word": "mwit"}]


def solve(word="MWIT"):
    return sum(format(ord(ch), "08b").count("1") for ch in word)


def check(word="MWIT"):
    out = 0
    for ch in word:
        v = ord(ch)
        while v:
            out += v % 2
            v //= 2
    return out
