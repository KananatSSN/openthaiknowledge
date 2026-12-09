"""ข้อ 17 — as in the 8352 recollection of the same paper: 256 players, each loser out at once: 255 matches, one court each at 100 baht, 25,500 baht (option 2)."""

from otk.sheets.mwit8352_math.q19 import check, solve  # noqa: F401

PARAMS = {'n': 256, 'cost': 100}
ANSWER = 25500
VARIANTS = [{'n': 100}, {'n': 2}, {'n': 1000, 'cost': 50}]
NOTE = "The stem says both 'พบกันหมด' (round robin) and 'ผู้ที่แพ้จะถูกคัดออกทันที' (knockout); the options fit a knockout, as the transcriber read it (a round robin would cost 3,264,000 baht)."
