"""ข้อ 10 — the leading digit is 1, 3 or 5 and the other three are distinct odd digits: 3 · 4 · 3 · 2 = 72.

The answer is how many integers in [lo, hi) have four distinct odd digits. ``check`` tests every integer."""

PARAMS = {'lo': 1000, 'hi': 6000}
ANSWER = 72
VARIANTS = [{'hi': 8000}, {'hi': 10000}, {'lo': 3000}]


def solve(lo=1000, hi=6000):
    lead = [d for d in (1, 3, 5, 7, 9) if lo // 1000 <= d < hi // 1000]
    return len(lead) * 4 * 3 * 2


def check(lo=1000, hi=6000):
    return sum(1 for n in range(lo, hi) if all(int(c) % 2 for c in str(n)) and len(set(str(n))) == 4)
