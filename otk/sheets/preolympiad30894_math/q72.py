"""ข้อ 72 — DB = EF = 4 and EF/FC = AD/DE give DE = 3/2, so AE = √(9 + 9/4) = 3√5/2.

``check`` finds EC and scales by AD : DB."""
import math

PARAMS = {'ad': 3, 'ab': 7, 'fc': 2}
ANSWER = 3 * math.sqrt(5) / 2
VARIANTS = [{'fc': 3}, {'ab': 8}, {'ad': 6, 'ab': 10, 'fc': 3}]


def solve(ad=3, ab=7, fc=2):
    return math.hypot(ad, ad * fc / (ab - ad))


def check(ad=3, ab=7, fc=2):
    return math.hypot(ab - ad, fc) * ad / (ab - ad)
