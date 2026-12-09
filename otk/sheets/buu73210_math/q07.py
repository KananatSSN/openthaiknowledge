"""ข้อ 7 — ยืม 1,880 บาท 3 เดือน ดอกเบี้ยเชิงเดียว 5% ต่อเดือน: 1,880(1 + 0.05 × 3) = 2,162 บาท.

The answer is 2,162. ``check`` adds the month's interest on the principal month by month."""


PARAMS = {"p": 1880.0, "r": 0.05, "n": 3}
ANSWER = 2162.0
VARIANTS = [{"n": 12}, {"r": 0.02}, {"p": 5000.0, "n": 6}]
TOL = 1e-6


def solve(p=1880.0, r=0.05, n=3):
    return p * (1 + r * n)


def check(p=1880.0, r=0.05, n=3):
    total = p
    for _ in range(n):
        total += p * r
    return total
