"""ข้อ 20 — 543 + 2025 = 2568, so A = 543 + 2025 = 2568 and B = 2568 − 2025 = 543: 3111.

``check`` takes whole cube roots; a is the 543, with 2568 replaced by a + 2025."""
PARAMS = {'a': 543}
ANSWER = 3111
VARIANTS = [{'a': 100}]


def solve(a=543):
    return 2 * a + 2025


def check(a=543):
    def root(n):
        lo, hi = 0, 10 ** 5
        while lo < hi:
            m = (lo + hi) // 2
            lo, hi = (m + 1, hi) if m ** 3 < n else (lo, m)
        assert lo ** 3 == n
        return lo
    c = a + 2025
    return root(a ** 3 + 2025 ** 3 + 3 * a * 2025 * c) + root(c ** 3 - 2025 ** 3 - 3 * c * 2025 * a)
