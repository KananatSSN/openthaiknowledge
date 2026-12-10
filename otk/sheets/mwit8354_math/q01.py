"""ข้อ 1 — the same item as MWIT 2568 round 1 (8519) item 1: a = 8q + 3, 3a = 26q + 1 with equal quotients, a = 35."""

from otk.sheets.mwit8519_math.q01 import check, solve  # noqa: F401

PARAMS = {"d1": 8, "r1": 3, "m": 3, "d2": 26, "r2": 1}
ANSWER = 35
VARIANTS = [{"d2": 25, "r2": 2}, {"r1": 1, "d2": 22, "r2": 5}, {"m": 2, "d2": 17, "r2": 3}]
