"""ข้อ 31 — White 16–20 are 5 tickets and the even red ones are 10: 15/40 = 3/8.

``check`` goes through the tickets."""
from fractions import Fraction

PARAMS = {'white': 20, 'red': 20, 'over': 15}
ANSWER = Fraction(3, 8)
VARIANTS = [{'over': 10}, {'red': 40}, {'white': 30, 'red': 10, 'over': 18}]


def solve(white=20, red=20, over=15):
    evens = (white + red) // 2 - white // 2
    return Fraction(white - over + evens, white + red)


def check(white=20, red=20, over=15):
    wins = [n for n in range(1, white + red + 1) if (n <= white and n > over) or (n > white and n % 2 == 0)]
    return Fraction(len(wins), white + red)
