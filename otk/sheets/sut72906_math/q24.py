"""ข้อ 24 — เส้นตรงผ่าน (1, 2, 3) ขนานกับแกน y: option 3 (the family of sut72901_math.q28; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut72901_math.q28 import check, solve  # noqa: F401

PARAMS = {"point": (1.0, 2.0, 3.0), "direction": (0.0, 1.0, 0.0)}
ANSWER = (3,)
VARIANTS = [{"direction": (1.0, 0.0, 0.0)}, {"direction": (0.0, 0.0, 1.0)}, {"point": (0.0, 0.0, 0.0), "direction": (1.0, 2.0, 3.0)}]
