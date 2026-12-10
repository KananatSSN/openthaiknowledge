"""ข้อ 2 — the picture has 6 triangles and 2 circles: 6 : 2 (option 4).

The answer is (triangles, circles) for the pictured shapes as (kind, shaded). ``check`` tallies with a dictionary."""

PARAMS = {'shapes': (('circle', True), ('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False), ('triangle', False), ('triangle', False), ('triangle', False))}
ANSWER = (6, 2)
VARIANTS = [{'shapes': (('circle', True), ('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False))}, {'shapes': (('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False), ('triangle', False), ('triangle', False), ('triangle', False))}, {'shapes': (('circle', True), ('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False), ('triangle', False), ('triangle', False), ('triangle', False), ('circle', True))}]
NOTE = 'The shapes are read from the picture.'


def solve(shapes=(('circle', True), ('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False), ('triangle', False), ('triangle', False), ('triangle', False))):
    kinds = [k for k, _ in shapes]
    return (kinds.count("triangle"), kinds.count("circle"))


def check(shapes=(('circle', True), ('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False), ('triangle', False), ('triangle', False), ('triangle', False))):
    t = {}
    for k, _ in shapes:
        t[k] = t.get(k, 0) + 1
    return (t.get("triangle", 0), t.get("circle", 0))
