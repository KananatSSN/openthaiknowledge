"""ข้อ 8 — the same question as the Big Brain set bound in 8367, solved there: 120, 75 and 105 kg in 15 kg trays make 20 trays (option 3)."""

from otk.sheets.swu8367_math.q19 import check, solve  # noqa: F401

PARAMS = {'total': 300, 'k': 3, 'less': 15}
ANSWER = 20
VARIANTS = [{'total': 400, 'less': 20}, {'less': 45}, {'total': 240, 'less': 12}]
