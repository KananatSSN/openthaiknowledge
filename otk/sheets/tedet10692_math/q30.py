"""ข้อ 30 — 9A = 1.11…106 with 48 ones, and the digits are 0, 1 and 6.

``check`` writes the decimal number; n is the number of terms 50."""
PARAMS = {'n': 50}
ANSWER = 51
VARIANTS = [{'n': 40}]


def solve(n=50):
    # 9A = 11…1/10ⁿ⁻¹ with n ones, less n/10ⁿ
    s = str(10 * int('1' * n) - n)
    return len(set(s)) + s.count('1')


def check(n=50):
    a = sum(k * 10 ** (n - k) for k in range(1, n + 1))        # A in units of the last place
    digits = []
    v = 9 * a
    for _ in range(n + 1):
        v, d = divmod(v, 10)
        digits.append(d)
    assert v == 0
    return len(set(digits)) + digits.count(1)
