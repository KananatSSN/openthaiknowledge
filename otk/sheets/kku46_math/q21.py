"""ข้อ 21 — 3-character codes from 10 digits and 26 letters with at least one of each: 36³ − 26³ − 10³ = 28,080.

The answer is the count (repeats allowed). The kku23631_math solver with letters for vowels."""

from otk.sheets.kku23631_math.q22 import check, solve  # noqa: F401

PARAMS = {'vowels': 26, 'digits': 10, 'length': 3}
ANSWER = 28080
VARIANTS = [{'length': 2}, {'digits': 5}, {'vowels': 5, 'digits': 5}]
