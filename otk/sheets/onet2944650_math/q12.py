"""ข้อ 12 — Singers must lie inside actors, apart from directors, and Da must be a singer: picture 5.

``check`` tests the premises on the regions each picture draws."""
PARAMS = {'da': 'singer'}
ANSWER = 5
VARIANTS = [{'da': 'actor only'}]               # picture 1 then fits too
# picture: (inner circle, outer circle, director meets, Da's place)
PICTURES = (('S', 'A', '', 'A'), ('A', 'S', '', 'S'), ('S', 'A', 'D', 'AD'), ('A', 'S', 'D', 'S'), ('S', 'A', 'D', 'AS'))


def solve(da='singer'):
    place = 'AS' if da == 'singer' else 'A'
    return next(i for i, (inner, outer, _, at) in enumerate(PICTURES, 1) if (inner, outer, at) == ('S', 'A', place))


def check(da='singer'):
    good = []
    for i, (inner, outer, crossing, at) in enumerate(PICTURES, 1):
        regions = {inner + outer, outer, 'D' if crossing else outer + 'D', outer + 'D'}
        all_singers_act = all('A' in r for r in regions if 'S' in r)
        none_direct = not any('S' in r and 'D' in r for r in regions)
        if all_singers_act and none_direct and ('S' in at) == (da == 'singer') and 'A' in at and 'D' not in at:
            good.append(i)
    return good[0]
