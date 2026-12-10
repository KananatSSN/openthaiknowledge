"""ข้อ 1.2 — with y = 20x + 50 and part kilograms rounded up, 12.3 kg should cost 20·13 + 50 = 310 baht; 270 baht is the price of 11 kg,
so the parcel was charged as 11 kg (a weighing or rounding error, or a 40-baht discount).

The answer is (correct price, weight charged). ``solve`` rounds up and inverts the line; ``check`` searches whole weights.
"""

import math

PARAMS = {"w": 12.3, "paid": 270, "m": 20, "b": 50}
ANSWER = (310, 11)
VARIANTS = [{"w": 4.0, "paid": 130}, {"w": 7.01}, {"paid": 410}]
NOTE = "An explanation item; recorded as the price that should have been charged and the weight that 270 baht corresponds to."


def solve(w=12.3, paid=270, m=20, b=50):
    return (m * math.ceil(w) + b, (paid - b) // m if (paid - b) % m == 0 else None)


def check(w=12.3, paid=270, m=20, b=50):
    should = next(m * k + b for k in range(1, 1000) if k >= w)
    charged = [k for k in range(0, 1000) if m * k + b == paid]
    return (should, charged[0] if charged else None)
