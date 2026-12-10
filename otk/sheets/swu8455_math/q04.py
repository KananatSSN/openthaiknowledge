"""ข้อ 4 — the same question as the Big Brain set bound in 8367, solved there: 43n/80 = 172 gives 320 marbles (option 1)."""

from otk.sheets.swu8367_math.q15 import check, solve  # noqa: F401

PARAMS = {'boxes': 8, 'bags': 10, 'a': 3, 'b': 7, 'total': 172}
ANSWER = 320
VARIANTS = [{'total': 86}, {'a': 4, 'total': 192}, {'boxes': 4, 'total': 232}]
