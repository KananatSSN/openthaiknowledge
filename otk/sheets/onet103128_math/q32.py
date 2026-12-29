"""ข้อ 32 — 256 = (−2)⁸, so there are 9 terms and the sum is (1 + 2⁹)/3 = 171.

``check`` adds the terms."""
PARAMS = {'ratio': -2, 'last': 256}
ANSWER = 171
VARIANTS = [{'last': 1024}, {'ratio': -3, 'last': 729}]


def solve(ratio=-2, last=256):
    return (last * ratio - 1) / (ratio - 1)


def check(ratio=-2, last=256):
    term, total = 1, 1
    while term != last:
        term *= ratio
        total += term
    return total
