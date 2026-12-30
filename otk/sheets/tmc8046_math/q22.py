"""ข้อ 22 — 336 women are 84% at the end, so 400 people are left and 20 men went; 120 − 105 = 15 of them wear glasses: n = 5.

``check`` tries the number of men who left; people is the 420 and share the 7/8."""
from fractions import Fraction

PARAMS = {'people': 420, 'share': Fraction(7, 8)}
ANSWER = 5
VARIANTS = [{'people': 420, 'share': Fraction(9, 10)}]


def solve(people=420, share=Fraction(7, 8)):
    women = people * Fraction(4, 5)
    return people - women / Fraction(84, 100) - 120 * (1 - share)


def check(people=420, share=Fraction(7, 8)):
    men, with_glasses = people // 5, 120 // 4
    for plain in range(men - with_glasses + 1):
        for glasses in range(with_glasses + 1):
            left = people - plain - glasses
            if 100 * (men - plain - glasses) == 16 * left and 120 - glasses == 120 * share:
                return plain

