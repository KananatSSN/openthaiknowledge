"""ข้อ 3 — Each member stands for one province and each province has a member, but nobody stands for them all.

``check`` builds a small parliament."""
PARAMS = {'provinces': 73}
ANSWER = '3'
VARIANTS = [{'provinces': 1}]


def solve(provinces=73):
    return '3' if provinces > 1 else 'ไม่มี'


def check(provinces=73):
    Y = range(provinces)
    seat = {x: x % provinces for x in range(2 * provinces)}     # two members for each province
    t = (all(any(seat[x] == y for y in Y) for x in seat), all(any(seat[x] == y for x in seat) for y in Y),
         any(all(seat[x] == y for y in Y) for x in seat), any(seat[x] == y for x in seat for y in Y))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
