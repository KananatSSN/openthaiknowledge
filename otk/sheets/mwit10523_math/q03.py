"""ข้อ 3 — as in the 8519 recollection of the same paper: c + a = 445 tickets and 120c + 180a = 66,000 baht: c = 235 children, a = 210 adults, so 25 more children (option 4)."""

from otk.sheets.mwit8519_math.q03 import check, solve  # noqa: F401

PARAMS = {'n': 445, 'total': 66000, 'pc': 120, 'pa': 180}
ANSWER = 25
VARIANTS = [{'total': 60000}, {'n': 400, 'total': 60000}, {'pc': 100, 'pa': 200, 'total': 60000}]
