"""ข้อ 3 — the posn2561_math solver with 30 positive divisors: this copy's handwritten solution counts '60 factors' as positive and negative ones, giving 720; the posn2561_math sheet keeps the 60-positive-divisor reading (10800)."""

from otk.sheets.posn2561_math.q03 import check, solve  # noqa: F401

PARAMS = {'divisors': 30, 'primes': 3}
ANSWER = 720
VARIANTS = [{'divisors': 12, 'primes': 3}, {'divisors': 60, 'primes': 2}, {'divisors': 36, 'primes': 3}, {'divisors': 24, 'primes': 2}, {'divisors': 1, 'primes': 3}]
NOTE = "'ตัวประกอบทั้งหมด 60 จำนวน' read as counting negative factors too, as this copy's solution does."
