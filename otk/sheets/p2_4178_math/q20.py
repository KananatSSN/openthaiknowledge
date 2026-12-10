"""ข้อ 20 — shop 1 sells at 729 − 150 = 579 baht and shop 2 at 690 − 115 = 575 baht, so shop 1 is 4 baht dearer (option 3).

Each shop is (price, discount). The answer is (the dearer shop, the difference), or "เท่ากัน". ``check`` counts up from the cheaper price."""

PARAMS = {'s1': (729, 150), 's2': (690, 115)}
ANSWER = ("ร้านที่ 1", 4)
VARIANTS = [{'s1': (729, 160)}, {'s2': (690, 111)}, {'s1': (500, 50), 's2': (480, 30)}]


def solve(s1=(729, 150), s2=(690, 115)):
    a, b = s1[0] - s1[1], s2[0] - s2[1]
    if a == b:
        return 'เท่ากัน'
    return ('ร้านที่ 1', a - b) if a > b else ('ร้านที่ 2', b - a)


def check(s1=(729, 150), s2=(690, 115)):
    a, b = s1[0], s2[0]
    for _ in range(s1[1]):
        a -= 1
    for _ in range(s2[1]):
        b -= 1
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return 'เท่ากัน' if k == 0 else ('ร้านที่ 1' if a == hi else 'ร้านที่ 2', k)
