"""ข้อ 1 — 1,004,000,006,000,005.

``check`` counts the places that are not zero; a is the number of millions of millions."""
PARAMS = {'a': 1004}
ANSWER = 12
VARIANTS = [{'a': 1014}]


def solve(a=1004):
    return str(a * 10 ** 12 + 6 * 10 ** 6 + 5).count('0')


def check(a=1004):
    places = {15 - k: d for k, d in enumerate(str(a))}
    places.update({6: '6', 0: '5'})
    return 16 - sum(d != '0' for d in places.values())

