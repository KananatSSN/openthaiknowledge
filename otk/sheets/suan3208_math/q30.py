"""ข้อ 30 — c + t = 78 and 2c + 3t = 192 give t = 36 and c = 42: the comic costs 6 more (ก false) and 7c = 294 ≠ 6t = 216
(ข false): option 4.

The answer is the option. ``check`` tries prices."""

PARAMS = {'s1': 78, 's2': 192}
ANSWER = 4
VARIANTS = [{'s1': 74, 's2': 188}, {'s1': 80, 's2': 204}, {'s1': 70, 's2': 186}]


def solve(s1=78, s2=192):
    t = s2 - 2 * s1
    c = s1 - t
    a, b = c - t == 8, 7 * c == 6 * t
    return {(True, True): 1, (True, False): 2, (False, True): 3, (False, False): 4}[(a, b)]


def check(s1=78, s2=192):
    c, t = next((c, s1 - c) for c in range(s1 + 1) if 2 * c + 3 * (s1 - c) == s2)
    a, b = c == t + 8, 7 * c == 6 * t
    return 1 if a and b else 2 if a else 3 if b else 4
