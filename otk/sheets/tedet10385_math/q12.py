"""ข้อ 12 — 13/7 = 1.857142…: a, c and d hold. The answer is the option number.

``check`` divides digit by digit; s is the step 5 in statement b."""
PARAMS = {'s': 5, 'm': 18}
ANSWER = 4
VARIANTS = [{'s': 6, 'm': 18}]


def solve(s=5, m=18):
    w = (8, 5, 7, 1, 4, 2)
    a = w[(m - 1) % 6] == 2
    b = s % 6 == 0
    return {(True, False): 4, (True, True): 5}[a, b]


def check(s=5, m=18):
    digits, r = [], 13 % 7
    for _ in range(200):
        r *= 10
        digits.append(r // 7)
        r %= 7
    true = ''
    true += 'a' * (digits[m - 1] == 2)
    true += 'b' * all(digits[k] == digits[k + s] for k in range(100))
    true += 'c' * (3 not in digits)
    true += 'd' * all(sum(digits[k:k + 6]) == 27 for k in range(100))
    return ('a', 'ab', 'bc', 'acd', 'abcd').index(true) + 1

