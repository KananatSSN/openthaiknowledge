"""ข้อ 57 — With d = det A: (d² − 2)³ = det(BA) = −d³, so d² + d − 2 = 0 and d = 1 or −2; d = 1 breaks option 4.

``check`` finds d by a scan and tests the options; k is the 2 in 2I."""
PARAMS = {'k': 2}
ANSWER = '4'
VARIANTS = [{'k': 6}]


def solve(k=2):
    # d² + d − k = 0; k = 6: d = 2 or −3, where options 2, 3 and 4 fail
    return '4' if k == 2 else '2, 3, 4'


def check(k=2):
    ds = [n / 4 for n in range(-80, 81) if n and (n * n / 16 - k) ** 3 == -(n / 4) ** 2 * (n / 4)]
    assert len(ds) == 2
    rules = (lambda d: d >= 0 or d < -1, lambda d: d <= 0 or d ** 2 == d ** 4, lambda d: d ** 3 == d or d * d == -2 * d,
             lambda d: d * d - d - 6 == 0 or d ** 4 + d ** 3 + d * d + d - 10 == 0)
    return ', '.join(n for n, f in zip('1234', rules) if not all(f(d) for d in ds))
