"""ข้อ 14 — ||x| − 2| = 68 (not −58), so |x| = 70: two numbers.

``check`` tries the whole numbers; right is the 63."""
PARAMS = {'right': 63}
ANSWER = 2
VARIANTS = [{'right': 4}, {'right': 1}]


def solve(right=63):
    count = 0
    for v in {5 + right, 5 - right}:
        if v >= 0:
            for a in {2 + v, 2 - v}:
                count += 2 if a > 0 else 1 if a == 0 else 0
    return count


def check(right=63):
    return sum(abs(abs(abs(x) - 2) - 5) == right for x in range(-500, 501))

