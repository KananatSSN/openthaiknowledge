"""ข้อ 8 — A square with one zero at the end does not exist: 431490910 is divisible by 10 but not by 100. The others are 1788², 2536², 3785² and 5321².

``check`` takes whole square roots; numbers are the options."""
from math import isqrt

PARAMS = {'numbers': (3196944, 6431296, 14326225, 28313041, 431490910)}
ANSWER = (431490910,)
VARIANTS = [{'numbers': (144, 150, 169)}]


def solve(numbers=(3196944, 6431296, 14326225, 28313041, 431490910)):
    out = []
    for n in numbers:
        m, p, square = n, 2, True
        while p * p <= m:
            e = 0
            while m % p == 0:
                m, e = m // p, e + 1
            square, p = square and e % 2 == 0, p + 1
        if not square or m > 1:
            out.append(n)
    return tuple(out)


def check(numbers=(3196944, 6431296, 14326225, 28313041, 431490910)):
    return tuple(n for n in numbers if isqrt(n) ** 2 != n)

