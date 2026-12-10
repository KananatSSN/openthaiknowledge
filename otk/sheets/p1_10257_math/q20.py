"""ข้อ 20 — hundreds = units + 4, tens = units + 3 and the digits add to 13: units 2, so 652.

The answer is the three-digit number. ``check`` tries all three-digit numbers."""

PARAMS = {'h_more': 4, 't_more': 3, 's': 13}
ANSWER = 652
VARIANTS = [{'s': 16}, {'h_more': 5, 's': 14}, {'h_more': 2, 't_more': 1, 's': 9}]


def solve(h_more=4, t_more=3, s=13):
    u, r = divmod(s - h_more - t_more, 3)
    return 100 * (u + h_more) + 10 * (u + t_more) + u if r == 0 else None


def check(h_more=4, t_more=3, s=13):
    hits = [n for n in range(100, 1000) if n // 100 == n % 10 + h_more and n // 10 % 10 == n % 10 + t_more and sum(map(int, str(n))) == s]
    return hits[0] if len(hits) == 1 else None
