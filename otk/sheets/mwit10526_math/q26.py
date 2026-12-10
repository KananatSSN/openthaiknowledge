"""ข้อ 31 — as in the 8352 recollection of the same paper: two equilateral triangles forming a hexagram: each triangle is 9 small triangles (a central hexagon of 6 and 3 tips), the 6 shaded
tips are 72, so a small triangle is 12 and the two triangles together are 2·9·12 = 216."""

from otk.sheets.mwit8352_math.q24 import check, solve  # noqa: F401

PARAMS = {'S': 72.0}
ANSWER = 216.0
VARIANTS = [{'S': 6.0}, {'S': 120.0}, {'S': 1.0}]
TOL = 1e-09
