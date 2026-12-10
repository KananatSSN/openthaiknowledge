"""ข้อ 14 — triangle มยร gives ยรม = 180 − 30 − 130 = 20; triangle มรว gives วมร = 180 − 85 − 60 = 35; quadrilateral มวสอ gives วสอ = 360 − 85
− 70 − 90 = 115 (option 2).

The answer is the three angles. ``check`` sums the angles again by subtraction from the polygon totals."""

PARAMS = {'ymr': 30, 'y': 130, 'mrw': 85, 'rwm': 60, 'mws': 70, 'wmo': 85, 'o': 90}
ANSWER = (20, 35, 115)
VARIANTS = [{'ymr': 40}, {'rwm': 50}, {'o': 80, 'mws': 75}]
NOTE = 'The marked angles are read from the figure.'


def solve(ymr=30, y=130, mrw=85, rwm=60, mws=70, wmo=85, o=90):
    return (180 - ymr - y, 180 - mrw - rwm, 360 - wmo - mws - o)


def check(ymr=30, y=130, mrw=85, rwm=60, mws=70, wmo=85, o=90):
    tri = lambda *a: 180 - sum(a)
    quad = lambda *a: 360 - sum(a)
    return (tri(y, ymr), tri(rwm, mrw), quad(o, mws, wmo))
