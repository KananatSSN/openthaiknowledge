"""ข้อ 19 — coupons go to multiples of 5 or 9 and shirts to multiples of 15. The last coupon is number 100 (not 96); every shirt winner
also gets a coupon, and there are 6, not 10; 36 gets no shirt; 90 gets both (statement 4).

The answer is the true statement. ``check`` hands out the prizes customer by customer."""

PARAMS = {'n': 100, 'c': (5, 9), 's': 15}
ANSWER = 4
VARIANTS = [{'n': 95}, {'s': 18}, {'n': 99}]


def solve(n=100, c=(5, 9), s=15):
    import math
    last = max(k for k in range(1, n + 1) if any(k % d == 0 for d in c))
    both = sum(1 for k in range(1, n + 1) if k % s == 0 and any(k % d == 0 for d in c))
    sts = [last == 96, both == 10, 36 % s == 0, 90 % s == 0 and any(90 % d == 0 for d in c)]
    del math
    ok = [i + 1 for i, x in enumerate(sts) if x]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(n=100, c=(5, 9), s=15):
    prizes = {k: set() for k in range(1, n + 1)}
    for k in prizes:
        if k % c[0] == 0 or k % c[1] == 0:
            prizes[k].add("coupon")
        if k % s == 0:
            prizes[k].add("shirt")
    coupon = [k for k in prizes if "coupon" in prizes[k]]
    sts = [coupon[-1] == 96, sum(1 for k in prizes if prizes[k] == {"coupon", "shirt"}) == 10, "shirt" in prizes.get(36, set()),
           prizes.get(90, set()) == {"coupon", "shirt"}]
    ok = [i + 1 for i, x in enumerate(sts) if x]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
