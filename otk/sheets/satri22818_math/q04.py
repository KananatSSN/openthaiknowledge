"""ข้อ 4 — equal remainders mean A divides the differences 291 and 97: A = 97. B ≡ −5 modulo 15, 18 and 48, so B = 720 − 5 = 715;
B − A = 618.

The answer is B − A. ``check`` tries every candidate."""

PARAMS = {'nums': (417, 708, 805), 'divs': (15, 18, 48), 'rems': (10, 13, 43)}
ANSWER = 618
VARIANTS = [{'rems': (12, 15, 45)}, {'nums': (417, 708, 999)}, {'divs': (15, 18, 40), 'rems': (10, 13, 35)}]


def solve(nums=(417, 708, 805), divs=(15, 18, 48), rems=(10, 13, 43)):
    import math
    A = math.gcd(*(abs(x - nums[0]) for x in nums[1:]))
    L = math.lcm(*divs)
    B = next(b for b in range(1, L + 1) if all(b % d == r for d, r in zip(divs, rems)))
    return B - A


def check(nums=(417, 708, 805), divs=(15, 18, 48), rems=(10, 13, 43)):
    A = max(a for a in range(1, max(nums)) if len({x % a for x in nums}) == 1)
    B = next(b for b in range(1, 10 ** 6) if all(b % d == r for d, r in zip(divs, rems)))
    return B - A
