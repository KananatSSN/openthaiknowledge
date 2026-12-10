"""ข้อ 2 — 41,853 in Thai digits is ๔๑,๘๕๓ (option 2).

The answer is the number written in Thai digits with thousands commas. ``solve`` maps each digit; ``check`` reads each option back to a number and keeps the match."""

PARAMS = {'n': 41853, 'opts': ['๔๑,๘๔๓', '๔๑,๘๕๓', '๕๑,๘๔๓', '๕๑,๘๕๓']}
ANSWER = "๔๑,๘๕๓"
VARIANTS = [{'n': 41843}, {'n': 51853}, {'n': 51843}]


def solve(n=41853, opts=['๔๑,๘๔๓', '๔๑,๘๕๓', '๕๑,๘๔๓', '๕๑,๘๕๓']):
    thai = '๐๑๒๓๔๕๖๗๘๙'
    return ''.join(thai[int(c)] if c.isdigit() else c for c in f'{n:,}')


def check(n=41853, opts=['๔๑,๘๔๓', '๔๑,๘๕๓', '๕๑,๘๔๓', '๕๑,๘๕๓']):
    thai = '๐๑๒๓๔๕๖๗๘๙'
    hits = [o for o in opts if int(''.join(str(thai.index(c)) for c in o if c in thai)) == n]
    return hits[0] if len(hits) == 1 else None
