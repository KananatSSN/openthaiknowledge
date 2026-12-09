"""ข้อ II.8 — X = 0.2022 2023 … 2565 has 4·544 = 2176 decimal places, 757 of them the digit 2, so 1419 are not 2.

The answer is the count. ``solve`` counts the digit 2 position by position with the usual place-value formula; ``check`` writes the
digits out.
"""

PARAMS = {"lo": 2022, "hi": 2565, "d": 2}
ANSWER = 1419
VARIANTS = [{"hi": 2030}, {"d": 0}, {"lo": 1000, "hi": 1999, "d": 1}]


def _count(N, d):
    """How many times digit d (1–9, or 0 inside 4-digit numbers) appears in the 4-digit forms of 0…N."""
    out, p = 0, 1
    for _ in range(4):
        high, cur, low = N // (10 * p), (N // p) % 10, N % p
        out += high * p + (p if cur > d else low + 1 if cur == d else 0)
        p *= 10
    return out


def solve(lo=2022, hi=2565, d=2):
    return 4 * (hi - lo + 1) - (_count(hi, d) - _count(lo - 1, d))


def check(lo=2022, hi=2565, d=2):
    s = "".join(str(v) for v in range(lo, hi + 1))
    return sum(1 for ch in s if ch != str(d))
