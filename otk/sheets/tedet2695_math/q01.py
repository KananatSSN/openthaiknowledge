"""ข้อ 1 — Star, triangle and square lie in CEF. The answer is the option number.

``check`` tests every sticker against the three sides; o lists the options."""
PARAMS = {'o': ('AFG', 'AEF', 'BCE', 'CEF', 'DEF')}
ANSWER = 4
VARIANTS = [{'o': ('CEF', 'AEF', 'BCE', 'AFG', 'DEF')}]


# measured in the picture: corners, then heart, disc, hexagon, star, triangle and square
PLACE = {'A': (391, 209), 'B': (291, 310), 'C': (282, 441), 'D': (383, 505), 'E': (530, 463), 'F': (596, 330), 'G': (541, 225)}
STICKER = ((505, 250), (388, 308), (327, 380), (405, 427), (507, 380), (533, 410))


def solve(o=('AFG', 'AEF', 'BCE', 'CEF', 'DEF')):
    side = lambda a, b, p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) > 0
    fit = []
    for k, t in enumerate(o, 1):
        a, b, c = (PLACE[x] for x in t)
        if sum(side(a, b, p) == side(b, c, p) == side(c, a, p) for p in STICKER) == 3:
            fit.append(k)
    return fit[0] if len(fit) == 1 else None


def check(o=('AFG', 'AEF', 'BCE', 'CEF', 'DEF')):
    area = lambda a, b, c: abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))
    for k, t in enumerate(o, 1):
        a, b, c = (PLACE[x] for x in t)
        if sum(area(a, b, p) + area(b, c, p) + area(c, a, p) == area(a, b, c) for p in STICKER) == 3:
            return k

