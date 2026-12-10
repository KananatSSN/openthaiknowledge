"""ข้อ 20 — in the table ดาวพฤหัส has the most moons, 63 (option 3).

The answer is the planet with the largest count. ``check`` compares each planet with every other."""

PARAMS = {'planets': ['โลก', 'ดาวอังคาร', 'ดาวพฤหัส', 'ดาวเสาร์', 'ดาวยูเรนัส', 'ดาวเนปจูน'], 'moons': [1, 2, 63, 60, 27, 13]}
ANSWER = "ดาวพฤหัส"
VARIANTS = [{'moons': [1, 2, 63, 82, 27, 13]}, {'moons': [1, 2, 3, 6, 27, 13]}, {'moons': [1, 2, 6, 6, 7, 14]}]


def solve(planets=['โลก', 'ดาวอังคาร', 'ดาวพฤหัส', 'ดาวเสาร์', 'ดาวยูเรนัส', 'ดาวเนปจูน'], moons=[1, 2, 63, 60, 27, 13]):
    return planets[moons.index(max(moons))]


def check(planets=['โลก', 'ดาวอังคาร', 'ดาวพฤหัส', 'ดาวเสาร์', 'ดาวยูเรนัส', 'ดาวเนปจูน'], moons=[1, 2, 63, 60, 27, 13]):
    for p, m in zip(planets, moons):
        if all(m > o for q, o in zip(planets, moons) if q != p):
            return p
    return None
