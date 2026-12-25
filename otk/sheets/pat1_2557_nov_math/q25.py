"""ข้อ 25 — s/x̄ against 2s/(2x̄ + 1): the first is greater unless s = 0, and the stem allows equal data, so ก can fail. The
coefficient of range also gets smaller, so ข is wrong. Neither holds.

If the data are not all equal (``equal_ok`` = False), ก is right. The new data are 2xᵢ + ``shift``. ``check`` tries small data
sets."""
from fractions import Fraction
from itertools import combinations_with_replacement

PARAMS = {'equal_ok': True, 'shift': 1}
ANSWER = 'ไม่มี'
VARIANTS = [{'equal_ok': False}, {'equal_ok': False, 'shift': 0}, {'equal_ok': False, 'shift': -1}]


def solve(equal_ok, shift):
    if equal_ok:
        return 'ไม่มี'
    return 'ก' if shift > 0 else 'ข' if shift < 0 else 'ไม่มี'


def check(equal_ok, shift):
    first = second = True
    for size in (2, 3, 4):
        for data in combinations_with_replacement((1, 2, 3, 5, 9), size):
            if len(set(data)) == 1 and not equal_ok:
                continue
            new = [2 * x + shift for x in data]

            def cv2(d):                                  # the square of s/x̄
                m = Fraction(sum(d), len(d))
                return sum((x - m) ** 2 for x in d) / len(d) / m ** 2
            spread = lambda d: Fraction(max(d) - min(d), max(d) + min(d))
            first &= cv2(data) > cv2(new)
            second &= spread(data) < spread(new)
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
