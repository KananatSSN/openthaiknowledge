"""ข้อ 12 — the duck is 1 kg 3 ขีด = 1,300 g and the fish 2,400 g, so the fish is heavier by 1,100 g (option 1).

The duck is (kilograms, ขีด); the fish is in grams. The answer is (the heavier, the difference in grams). ``check`` counts up from the lighter one."""

PARAMS = {'duck': (1, 3), 'fish': 2400}
ANSWER = ("ปลา", 1100)
VARIANTS = [{'fish': 1800}, {'duck': (2, 7)}, {'duck': (0, 9), 'fish': 1250}]


def solve(duck=(1, 3), fish=2400):
    d = 1000 * duck[0] + 100 * duck[1]
    return ('ปลา', fish - d) if fish > d else ('เป็ด', d - fish)


def check(duck=(1, 3), fish=2400):
    d = 0
    for _ in range(duck[0]):
        d += 1000
    for _ in range(duck[1]):
        d += 100
    lo, hi = sorted((d, fish))
    k = 0
    while lo + k < hi:
        k += 1
    return ('ปลา' if fish == hi else 'เป็ด', k)
