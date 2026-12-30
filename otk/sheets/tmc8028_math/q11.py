"""ข้อ 11 — k odd and 71 − k even numbers have at least the sum k² + (71 − k)(72 − k), and k must be even: 2566 for k = 38, 2592 for k = 40.

``check`` builds the smallest sums number by number; s is the 2568."""
PARAMS = {'s': 2568}
ANSWER = 38
VARIANTS = [{'s': 2600}]


def solve(s=2568):
    return max(k for k in range(72) if k % 2 == s % 2 and k * k + (71 - k) * (72 - k) <= s)


def check(s=2568):
    best = 0
    for k in range(72):
        low = sum(range(1, 2 * k, 2)) + sum(range(2, 2 * (71 - k) + 1, 2))
        # the largest number can be raised in steps of 2
        if low <= s and (s - low) % 2 == 0:
            best = k
    return best

