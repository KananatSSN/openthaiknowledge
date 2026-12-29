"""ข้อ 23 — m = 40, and the 40 numerators add to 40 + √a(−1 + … + 38) = 40 + 740√a.

``check`` adds the terms for one value of a."""
PARAMS = {'last': 38}
ANSWER = 740
VARIANTS = [{'last': 18}, {'last': 8}]


def solve(last=38):
    return (last + 2) * (last - 1) // 2


def check(last=38):
    root, m = 0.5, 1                            # √a = 0.5
    while m - 2 != last:
        m += 1
    s = sum((1 + (n - 2) * root) / (1 - root ** 2) for n in range(1, m + 1))
    return (s * (1 - root ** 2) - m) / root
