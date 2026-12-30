"""ข้อ 4 — Nine sheets show their upper corner, two more only a lower one.

``check`` looks for the fewest sheets with all the corners; c lists the corners in the figure, with legs of 390."""
PARAMS = {'c': [('top', 128, 102), ('top', 161, 205), ('top', 205, 325), ('top', 246, 427), ('top', 222, 512), ('top', 390, 429), ('top', 273, 250), ('top', 128, 390), ('top', 128, 458), ('right', 518, 848), ('right', 780, 819), ('right', 612, 902), ('right', 663, 640), ('right', 925, 902), ('foot', 128, 848), ('foot', 222, 902), ('foot', 128, 902)]}
ANSWER = 11
VARIANTS = [{'c': [('top', 128, 102), ('top', 161, 205), ('top', 205, 325), ('top', 246, 427), ('top', 222, 512), ('top', 390, 429), ('top', 273, 250), ('top', 128, 390), ('top', 128, 458), ('right', 518, 848), ('right', 780, 819), ('right', 612, 902), ('right', 663, 640), ('right', 925, 902), ('foot', 128, 848), ('foot', 222, 902)]}]


def solve(c=[('top', 128, 102), ('top', 161, 205), ('top', 205, 325), ('top', 246, 427), ('top', 222, 512), ('top', 390, 429), ('top', 273, 250), ('top', 128, 390), ('top', 128, 458), ('right', 518, 848), ('right', 780, 819), ('right', 612, 902), ('right', 663, 640), ('right', 925, 902), ('foot', 128, 848), ('foot', 222, 902), ('foot', 128, 902)]):
    tops = set()
    for kind, x, y in c:
        tops.add((x - 390 * (kind == 'right'), y - 390 * (kind != 'top')))
    return len(tops)


def check(c=[('top', 128, 102), ('top', 161, 205), ('top', 205, 325), ('top', 246, 427), ('top', 222, 512), ('top', 390, 429), ('top', 273, 250), ('top', 128, 390), ('top', 128, 458), ('right', 518, 848), ('right', 780, 819), ('right', 612, 902), ('right', 663, 640), ('right', 925, 902), ('foot', 128, 848), ('foot', 222, 902), ('foot', 128, 902)]):
    left = {tuple(p) for p in c}
    count = 0
    while left:
        kind, x, y = min(left)
        # the place of the right angle of this sheet
        a, b = {'top': (x, y + 390), 'right': (x - 390, y), 'foot': (x, y)}[kind]
        sheet = {('top', a, b - 390), ('right', a + 390, b), ('foot', a, b)}
        assert left & sheet
        left -= sheet
        count += 1
    return count

