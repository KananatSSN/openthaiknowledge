"""ข้อ 25 — as MWIT 2567 round 1 (8353), solved there: 2023 = 7·17² has n = 2 prime factors and 7920 = 2⁴·3²·5·11 has m = 4: 5n − m = 6 (option 1)."""

from otk.sheets.mwit8353_math.q03 import check, solve  # noqa: F401

PARAMS = {'A': 2023, 'B': 7920}
ANSWER = 6
VARIANTS = [{'A': 2024}, {'B': 2310}, {'A': 30, 'B': 64}]
