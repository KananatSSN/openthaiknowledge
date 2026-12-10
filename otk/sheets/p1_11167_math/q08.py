"""ข้อ 8 — three children face inward in a ring; อัน's right hand holds อิม's left, so going right-to-left round the ring the order is อัน, อิม, แนน, and แนน's right hand holds อัน (option 2).

Facing inward, each child's right hand reaches the next child counter-clockwise (seen from above). The answer is who holds `who`'s right hand. ``check`` seats the children at angles round the circle and picks the neighbour on the side of `who`'s right hand."""

PARAMS = {'names': ['แนน', 'อิม', 'อัน'], 'known': ('อัน', 'อิม'), 'who': 'แนน'}
ANSWER = "อัน"
VARIANTS = [{'who': 'อิม'}, {'who': 'อัน'}, {'known': ('แนน', 'อัน'), 'who': 'อิม'}]


def solve(names=['แนน', 'อิม', 'อัน'], known=('อัน', 'อิม'), who='แนน'):
    a, b = known
    rest = [x for x in names if x not in (a, b)][0]
    ring = [a, b, rest]
    i = ring.index(who)
    return ring[(i + 1) % 3]


def check(names=['แนน', 'อิม', 'อัน'], known=('อัน', 'อิม'), who='แนน'):
    import math
    a, b = known
    order = [a, b] + [x for x in names if x not in (a, b)]
    pos = {p: (math.cos(2 * math.pi * k / 3), math.sin(2 * math.pi * k / 3)) for k, p in enumerate(order)}
    x, y = pos[who]
    right = (-y, x)
    for p in order:
        if p != who and (pos[p][0] - x) * right[0] + (pos[p][1] - y) * right[1] > 0:
            return p
    return None
