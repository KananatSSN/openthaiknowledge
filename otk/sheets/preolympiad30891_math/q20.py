"""ข้อ 20 — lcm(18, 30, 84) = 1260, so the intended number is 1267 and its digits add to 16.

(Read literally, 7 itself also leaves 7; the options intend the next number.) ``check`` counts up."""
import math

PARAMS = {'d': (18, 30, 84), 'r': 7}
ANSWER = 16
VARIANTS = [{'r': 5}, {'d': (12, 15, 20)}, {'d': (14, 21), 'r': 3}]


def solve(d=(18, 30, 84), r=7):
    return sum(map(int, str(math.lcm(*d) + r)))


def check(d=(18, 30, 84), r=7):
    n = r + 1
    while any(n % k != r for k in d):
        n += 1
    total = 0
    while n:
        n, digit = divmod(n, 10)
        total += digit
    return total
