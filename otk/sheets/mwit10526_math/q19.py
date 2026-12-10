"""ข้อ 21 — as in the 8352 recollection of the same paper: houses A, B, C, D on a square with bridges AB, BC, CD, DA and AC: removing 2 of the 5 leaves 3 bridges, which must form a spanning
tree; the matrix-tree theorem gives 8."""

from otk.sheets.mwit8352_math.q21 import check, solve  # noqa: F401

PARAMS = {'edges': (('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A'), ('A', 'C')), 'remove': 2}
ANSWER = 8
VARIANTS = [{'edges': (('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A'), ('A', 'C'), ('B', 'D')), 'remove': 3}, {'edges': (('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A')), 'remove': 1}, {'edges': (('A', 'B'), ('B', 'C'), ('C', 'A'), ('C', 'D')), 'remove': 1}]
