"""ข้อ 1 — 90 − 70 = 20: กีตาร์ walked 20 m less than การ์ตูน (option 2).

The answer is (who walked further, the difference), or "เท่ากัน" when equal. ``check`` counts up from the smaller."""

PARAMS = {'na': 'กีตาร์', 'a': 70, 'nb': 'การ์ตูน', 'b': 90}
ANSWER = ("การ์ตูน", 20)
VARIANTS = [{'b': 100}, {'a': 95}, {'a': 45, 'b': 45}]


def solve(na='กีตาร์', a=70, nb='การ์ตูน', b=90):
    if a == b:
        return "เท่ากัน"
    return (na, a - b) if a > b else (nb, b - a)


def check(na='กีตาร์', a=70, nb='การ์ตูน', b=90):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return "เท่ากัน" if k == 0 else (na if a == hi else nb, k)
