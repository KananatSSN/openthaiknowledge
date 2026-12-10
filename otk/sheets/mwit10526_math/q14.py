"""ข้อ 16 — as in the 8352 recollection of the same paper: four teams, round robin, 2/1/0 points; A–B is the only draw, all four totals differ and D has the least: C (the team not
mentioned) has 4 points in every such table."""

from otk.sheets.mwit8352_math.q18 import check, solve  # noqa: F401

PARAMS = {'draw': ('A', 'B'), 'last': 'D'}
ANSWER = 4
VARIANTS = [{'last': 'C'}, {'draw': ('A', 'C'), 'last': 'D'}, {'draw': ('C', 'D'), 'last': 'A'}]
