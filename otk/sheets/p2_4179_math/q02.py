"""ข้อ 2 — 3, 1 and 4 beads show 314, written ๓๑๔ in Thai digits (option 1).

The abacus is (hundreds, tens, ones beads). The answer is the number in Thai digits. ``check`` reads the Thai digits back."""

PARAMS = {'beads': (3, 1, 4)}
ANSWER = "๓๑๔"
VARIANTS = [{'beads': (4, 1, 3)}, {'beads': (3, 0, 5)}, {'beads': (9, 9, 9)}]


def solve(beads=(3, 1, 4)):
    thai = '๐๑๒๓๔๕๖๗๘๙'
    return ''.join(thai[b] for b in beads).lstrip('๐') or '๐'


def check(beads=(3, 1, 4)):
    thai = '๐๑๒๓๔๕๖๗๘๙'
    n = 100 * beads[0] + 10 * beads[1] + beads[2]
    for a in thai:
        for b in thai:
            for c in thai:
                s = (a + b + c).lstrip('๐') or '๐'
                if 100 * thai.index(a) + 10 * thai.index(b) + thai.index(c) == n:
                    return s
    return None
