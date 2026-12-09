"""ข้อ 24 — as in the 8352 recollection of the same paper: circles of radius 4, 6, …, 14 touching inside at one point; shaded: the disc of radius 4 and the rings 6–8 and 10–12: (16 + 28 + 44)/196
= 22/49, so b − a = 27."""

from otk.sheets.mwit8352_math.q26 import check, solve  # noqa: F401

PARAMS = {'r0': 4, 'step': 2, 'n': 6}
ANSWER = 27
VARIANTS = [{'r0': 2}, {'step': 1}, {'n': 4}]
