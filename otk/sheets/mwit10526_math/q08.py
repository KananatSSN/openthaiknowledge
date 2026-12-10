"""ข้อ 8 — as in the 8352 recollection of the same paper: X = abc4 and Y = 5X with Y's units digit = X's tens digit and Y's tens digit = X's hundreds digit: 5X ends in 0, so c = 0; then
Y's tens digit is 2, so b = 2; Y has four digits only for a = 1: X = 1204, digit sum 7."""

from otk.sheets.mwit8352_math.q08 import check, solve  # noqa: F401

PARAMS = {'u': 4, 'k': 5}
ANSWER = 7
VARIANTS = [{'u': 2}, {'u': 6}, {'k': 3, 'u': 5}]
