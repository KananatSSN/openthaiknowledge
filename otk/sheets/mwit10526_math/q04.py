"""ข้อ 4 — as in the 8352 recollection of the same paper: distinct positive M, W, I, T with product 2565 = 3³·5·19: the sum is largest when three factors are as small as possible,
1 + 3 + 5 + 171 = 180, so (M + W + I + T)/2 = 90 (option 3)."""

from otk.sheets.mwit8352_math.q04 import check, solve  # noqa: F401

PARAMS = {'N': 2565}
ANSWER = 90.0
VARIANTS = [{'N': 210}, {'N': 1000}, {'N': 360}]
