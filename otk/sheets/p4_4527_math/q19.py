"""ข้อ 19 — 646 + 273 = 919 kg fetched 82,710 baht: 90 baht a kilogram (option 2).

The answer is total ÷ (w1 + w2). ``check`` tries prices."""

PARAMS = {'w1': 646, 'w2': 273, 'total': 82710}
ANSWER = 90
VARIANTS = [{'total': 91900}, {'w2': 354, 'total': 100000}, {'w1': 120, 'w2': 80, 'total': 15000}]


def solve(w1=646, w2=273, total=82710):
    q, r = divmod(total, w1 + w2)
    return q if r == 0 else None


def check(w1=646, w2=273, total=82710):
    for p in range(1, total + 1):
        if p * (w1 + w2) == total:
            return p
    return None
