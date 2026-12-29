"""ข้อ 9 — a is 3 or −1, so S = {5, 1}, a subset of {1, 3, 5, 7} only.

The answer lists the options that contain S. ``check`` tests each x by its rule."""

OPTIONS = ((1, 3, 5, 7), (3, 4, 5, 6), (-2, 1, 2, 3), (-2, -1, 1, 2), (-5, -2, 2, 5))
PARAMS = {'centre': 1, 'gap': 2, 'shift': 2}
ANSWER = '1'
VARIANTS = [{'gap': 1}, {'shift': -1}, {'centre': 0, 'gap': 2, 'shift': 0}]


def solve(centre=1, gap=2, shift=2):
    S = {centre + gap + shift, centre - gap + shift}
    return ', '.join(str(i) for i, o in enumerate(OPTIONS, 1) if S <= set(o)) or 'ไม่มี'


def check(centre=1, gap=2, shift=2):
    S = [x for x in range(-30, 31) if abs(x - shift - centre) == gap]
    return ', '.join(str(i) for i, o in enumerate(OPTIONS, 1) if all(x in o for x in S)) or 'ไม่มี'
