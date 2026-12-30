"""ข้อ 17 — A square and four triangles. The answer is the option number.

``check`` takes the faces from the seven pieces; o lists the faces (r four-sided, t triangle, c circle, h hexagon)."""
PARAMS = {'o': ('rrrtt', 'rrrrrr', 'c', 'rtttt', 'htttttt')}
ANSWER = 4
VARIANTS = [{'o': ('rtttt', 'rrrrrr', 'c', 'rrrtt', 'htttttt')}]


def solve(o=('rrrtt', 'rrrrrr', 'c', 'rtttt', 'htttttt')):
    return o.index('r' + 't' * 4) + 1


def check(o=('rrrtt', 'rrrrrr', 'c', 'rtttt', 'htttttt')):
    oblong, square = {5, 3}, {4}               # sides of the four-sided pieces in the picture
    def build(faces):
        pieces = {'r': 3, 't': 4}
        enough = all(faces.count(f) <= pieces.get(f, 0) for f in faces)
        # three four-sided faces stand side by side only if the square is as high as the oblongs
        return enough and (faces.count('r') < 3 or bool(oblong & square))
    fit = [k for k, f in enumerate(o, 1) if build(f)]
    return fit[0] if len(fit) == 1 else None

