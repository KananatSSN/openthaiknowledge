"""ข้อ 19 — 1615201561, 172135352171 and 18285670562881.

``check`` builds the rows by adding; p is the power of ten in row 7."""
from math import comb

PARAMS = {'p': 5}
ANSWER = 17
VARIANTS = [{'p': 7}]


def solve(p=5):
    row = lambda n: int(''.join(str(comb(n - 1, k)) for k in range(n)))
    return row(7) // 10 ** p % 10 + row(8) // 10 ** 10 % 10 + row(9) // 10 ** 12 % 10


def check(p=5):
    line, text = [1], {}
    for n in range(1, 10):
        text[n] = ''.join(map(str, line))
        line = [1] + [a + b for a, b in zip(line, line[1:])] + [1]
    assert text[6] == '15101051'
    return int(text[7][-p - 1]) + int(text[8][-11]) + int(text[9][-13])

