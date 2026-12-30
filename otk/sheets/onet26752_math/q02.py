"""ข้อ 2 — Rational numbers are never irrational (1 is wrong) and 0 is an integer as well (4 is wrong). A rational number other than 0 times √2 is irrational and an irrational number is not good for every factor, so 2 is right; 3 describes the irrational numbers and is right too. The answer is the pair of options.

``check`` tests numbers of the form a + b√2; zero tells whether 4 says that 0 is an integer."""
PARAMS = {'zero': False}
ANSWER = (2, 3)
VARIANTS = [{'zero': True}]


def solve(zero=False):
    return (2, 3, 4) if zero else (2, 3)


def check(zero=False):
    nums = [(a, b) for a in range(-3, 4) for b in range(-3, 4)]   # a + b√2 is rational when b = 0
    irr = [(a, b) for a, b in nums if b]
    one = any(b == 0 and (a, b) in irr for a, b in nums)
    # (a + b√2)(c + d√2) has the irrational part ad + bc
    always = [(a, b) for a, b in nums if all(a * d + b * c == 0 for c, d in irr)]
    two = always == [(0, 0)]
    def repeats(p, d):
        seen = set()
        while p not in seen:
            seen.add(p)
            p = p % d * 10
        return len(seen) <= d + 1
    three = all(repeats(p, d) for d in range(1, 30) for p in range(d))   # every fraction repeats
    four = {k for k in range(-3, 4) if k < 0 or k > 0 or zero} == set(range(-3, 4))
    return tuple(k for k, ok in enumerate((one, two, three, four), 1) if ok)

