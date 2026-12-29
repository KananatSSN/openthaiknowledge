"""ข้อ 33 — Q₃ is P₇₅, and between P₆₀ and P₇₅ lie about 15% of 400 = 60 students.

``check`` ranks the students and counts the places between."""
PARAMS = {'students': 400, 'quartile': 3, 'percentile': 60}
ANSWER = 60
VARIANTS = [{'percentile': 50}, {'students': 200, 'quartile': 1, 'percentile': 35}]


def solve(students=400, quartile=3, percentile=60):
    return abs(25 * quartile - percentile) * students / 100


def check(students=400, quartile=3, percentile=60):
    a, b = sorted((quartile * students / 4, percentile * students / 100))
    return sum(1 for place in range(1, students + 1) if a < place <= b)
