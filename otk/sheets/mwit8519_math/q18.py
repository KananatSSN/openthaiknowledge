"""ข้อ 18.1 — the ASCII codes of M, W, I, T are 77, 87, 73, 84: 2·77 − 87 + 73 − 84 = 56.

The answer is the value. ``solve`` uses ``ord``; ``check`` counts letters from A = 65 along the alphabet.
"""

import string

PARAMS = {"word": "MWIT", "coef": (2, -1, 1, -1)}
ANSWER = 56
VARIANTS = [{"word": "KVIS"}, {"coef": (1, 1, 1, 1)}, {"word": "MATH", "coef": (1, -1, 1, -1)}]
NOTE = "Read with the decimal ASCII codes, as the transcriber did; with binary codes the answer would change."


def solve(word="MWIT", coef=(2, -1, 1, -1)):
    return sum(c * ord(ch) for c, ch in zip(coef, word))


def check(word="MWIT", coef=(2, -1, 1, -1)):
    return sum(c * (65 + string.ascii_uppercase.index(ch)) for c, ch in zip(coef, word))
