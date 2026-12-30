"""ข้อ 11 — k even and 71 − k odd numbers have at least the sum k(k + 1) + (71 − k)²: 2562 for k = 37 and 2571 for k = 38.

``check`` builds the smallest sums and tests the parity; s is the 2568."""
PARAMS = {'s': 2568}
ANSWER = 37
VARIANTS = [{'s': 2600}]


def solve(s=2568):
    return max(k for k in range(72) if k * (k + 1) + (71 - k) ** 2 <= s and (s - 71 + k) % 2 == 0)


def check(s=2568):
    best = None
    for k in range(72):
        numbers = [2 * j for j in range(1, k + 1)] + [2 * j - 1 for j in range(1, 72 - k)]
        rest = s - sum(numbers)
        # an even rest can be added to the largest number of one kind
        if rest >= 0 and rest % 2 == 0:
            numbers[k - 1 if k else -1] += rest
            assert len(set(numbers)) == 71 and sum(numbers) == s
            best = k
    return best
