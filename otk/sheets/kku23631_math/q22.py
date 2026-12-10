"""ข้อ 22 — 10 symbols per place, 3 places: 10³ − 5³ (all vowels) − 5³ (all digits) = 750.

The answer is the count. ``check`` lists the passwords."""

PARAMS = {'vowels': 5, 'digits': 5, 'length': 3}
ANSWER = 750
VARIANTS = [{'length': 2}, {'digits': 10}, {'vowels': 3, 'length': 4}]


def solve(vowels=5, digits=5, length=3):
    return (vowels + digits) ** length - vowels ** length - digits ** length


def check(vowels=5, digits=5, length=3):
    from itertools import product
    syms = ["v"] * vowels + ["d"] * digits
    return sum(1 for p in product(range(len(syms)), repeat=length) if {syms[i] for i in p} == {"v", "d"})
