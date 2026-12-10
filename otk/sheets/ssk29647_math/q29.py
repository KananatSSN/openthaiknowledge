"""ข้อ 1.29 — ∠FCA corresponds to ∠EDC = 70° and is the exterior angle of ABC: 55 + b = 70, so b = 15 and b + 15 = 30.

The answer is b + 15. The figure is read as the transcript describes it. ``check`` uses the angle sum of ABC with ∠ACB = 180 − 70."""

PARAMS = {'edc': 70, 'bac': 55}
ANSWER = 30
VARIANTS = [{'edc': 80}, {'bac': 40}, {'edc': 100, 'bac': 30}]
NOTE = 'The figure is read as the transcript describes it.'


def solve(edc=70, bac=55):
    return edc - bac + 15


def check(edc=70, bac=55):
    acb = 180 - edc                      # supplement of the corresponding angle at C
    b = 180 - bac - acb
    return b + 15
