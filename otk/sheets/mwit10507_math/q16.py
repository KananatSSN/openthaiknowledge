"""ข้อ 21 — as MWIT 2567 round 1 (8353), solved there: fill an m × n grid with 2 or −2 so every row and column has a positive product: the top-left (m − 1) × (n − 1) block is free and the
rest is forced, 2^((m − 1)(n − 1)) = 16 for 3 × 3."""

from otk.sheets.mwit8353_math.q18 import check, solve  # noqa: F401

PARAMS = {'m': 3, 'n': 3}
ANSWER = 16
VARIANTS = [{'m': 2, 'n': 2}, {'m': 2, 'n': 4}, {'m': 3, 'n': 4}]
