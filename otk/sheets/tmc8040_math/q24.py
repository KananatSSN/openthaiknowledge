"""ข้อ 24 — Khuat and Ngoen contradict each other, so one of them has the one true statement; then "I did not do it" is false: Khen.

``check`` counts true statements for each culprit; t is the number of true statements."""
PARAMS = {'t': 1}
ANSWER = 'เคน'
VARIANTS = [{'t': 3}]


def solve(t=1):
    # t = 3: Khai, Khen and Ngoen speak the truth, so Khuat did it
    return 'เคน' if t == 1 else 'ขวด'


def check(t=1):
    found = []
    for who in ('ไก่', 'ขวด', 'เคน', 'เงิน'):
        second = who == 'เงิน'
        if sum((who == 'ขวด', second, who != 'เคน', not second)) == t:
            found.append(who)
    assert len(found) == 1
    return found[0]
