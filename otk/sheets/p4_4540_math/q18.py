"""ข้อ 18 — 1,890 ÷ 30 = 63 crates fetched 75,600 baht, so 75,600 ÷ 63 = 1,200 baht a crate (option 1). The answer is the value of that number sentence. ``check`` finds the price by search."""

PARAMS = {'bottles': 1890, 'per': 30, 'total': 75600}
ANSWER = 1200
VARIANTS = [{'total': 63000}, {'per': 45}, {'bottles': 600, 'per': 24, 'total': 7500}]


def solve(bottles=1890, per=30, total=75600):
    crates, r = divmod(bottles, per)
    q, r2 = divmod(total, crates)
    return q if r == 0 and r2 == 0 else None


def check(bottles=1890, per=30, total=75600):
    crates = 0
    while crates * per < bottles:
        crates += 1
    for p in range(1, total + 1):
        if p * crates == total:
            return p
    return None
