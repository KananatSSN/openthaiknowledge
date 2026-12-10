"""ข้อ 18 — (37 × 50) − 860 = 990 kg left (option 2). The answer is the value of that number sentence. ``check`` weighs basket by basket."""

PARAMS = {'baskets': 37, 'kg': 50, 'sold': 860}
ANSWER = 990
VARIANTS = [{'sold': 900}, {'baskets': 40}, {'baskets': 12, 'kg': 25, 'sold': 175}]


def solve(baskets=37, kg=50, sold=860):
    return baskets * kg - sold


def check(baskets=37, kg=50, sold=860):
    t = 0
    for _ in range(baskets):
        t += kg
    return t - sold
