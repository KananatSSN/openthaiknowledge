"""ข้อ 17.2 — 31 is not prime in Z[√−6]: 31 = (5 + √−6)(5 − √−6), so 31 divides that product but neither factor (ssru72746 ข้อ 17.1).

The paper asks for an example; the answer records the verdict for the key's example 31.
"""

from otk.sheets.ssru72746_math.q24 import check, solve  # noqa: F401

PARAMS = {"q": 31, "d": 6}
ANSWER = "not prime"
VARIANTS = [{"q": 7}, {"q": 5}, {"q": 13}]
NOTE = "The paper asks for an example of a non-prime element; recorded as the verdict for the key's example 31."
