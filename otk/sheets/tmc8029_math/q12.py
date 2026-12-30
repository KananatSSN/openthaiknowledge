"""ข้อ 12 — k even and 63 − k odd numbers have at least the sum k(k + 1) + (63 − k)², and k must be even: 2017 for k = 32, 2031 for k = 34.

``check`` builds the smallest sums and tests the parity; s is the 2025."""
PARAMS = {'s': 2025}
ANSWER = 32
VARIANTS = [{'s': 2100}]


def solve(s=2025):
    return max(k for k in range(64) if k * (k + 1) + (63 - k) ** 2 <= s and (s - 63 + k) % 2 == 0)


def check(s=2025):
    best = None
    for k in range(64):
        numbers = [2 * j for j in range(1, k + 1)] + [2 * j - 1 for j in range(1, 64 - k)]
        rest = s - sum(numbers)
        # an even rest can be added to the largest number of one kind
        if rest >= 0 and rest % 2 == 0:
            numbers[k - 1 if k else -1] += rest
            assert len(set(numbers)) == 63 and sum(numbers) == s
            best = k
    return best

