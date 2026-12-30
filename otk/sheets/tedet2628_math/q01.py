"""ข้อ 1 — The log, the can, the glass, the battery, the cone and the flask.

``check`` strikes out the things without a round base; o lists the things."""
PARAMS = {'o': ('die', 'log', 'eraser', 'gift', 'can', 'glass', 'pyramid', 'rubik', 'battery', 'cone', 'prism', 'flask')}
ANSWER = 6
VARIANTS = [{'o': ('die', 'log', 'eraser', 'gift', 'can', 'glass', 'pyramid', 'rubik', 'battery', 'can', 'cone', 'flask')}]


def solve(o=('die', 'log', 'eraser', 'gift', 'can', 'glass', 'pyramid', 'rubik', 'battery', 'cone', 'prism', 'flask')):
    return sum(w in ('log', 'can', 'glass', 'battery', 'cone', 'flask') for w in o)


def check(o=('die', 'log', 'eraser', 'gift', 'can', 'glass', 'pyramid', 'rubik', 'battery', 'cone', 'prism', 'flask')):
    corners = {'die': 4, 'eraser': 4, 'gift': 4, 'pyramid': 3, 'rubik': 4, 'prism': 3}
    return len(o) - sum(w in corners for w in o)

