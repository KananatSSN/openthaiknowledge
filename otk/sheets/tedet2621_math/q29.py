"""ข้อ 29 — Without coins four ways, with five coins three.

``check`` tries all numbers of coins and notes; s is the 500 baht."""
PARAMS = {'s': 500}
ANSWER = 7
VARIANTS = [{'s': 800}]


def solve(s=500):
    n = 0
    for tens in (0, 5):
        fifties = (s - 10 * tens) // 50
        n += sum((fifties - k) % 2 == 0 and 0 <= (fifties - k) // 2 <= 6 for k in range(7))
    return n


def check(s=500):
    return sum(10 * a + 50 * b + 100 * c == s for a in range(7) for b in range(7) for c in range(7))

