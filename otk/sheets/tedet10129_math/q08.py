"""ข้อ 8 — Four hours and a half. The answer is the option number.

``check`` lets the clocks run; o lists start and end."""
PARAMS = {'o': [[1400, 1820], [1525, 1800], [1550, 1900], [1600, 2030], [1740, 2100]]}
ANSWER = 4
VARIANTS = [{'o': [[1525, 1800], [1550, 1900], [1600, 2030], [1740, 2100], [1400, 1820]]}]


def solve(o=[[1400, 1820], [1525, 1800], [1550, 1900], [1600, 2030], [1740, 2100]]):
    m = [(b // 100 - a // 100) * 60 + b % 100 - a % 100 for a, b in o]
    return m.index(max(m)) + 1


def check(o=[[1400, 1820], [1525, 1800], [1550, 1900], [1600, 2030], [1740, 2100]]):
    def run(a, b):
        n = 0
        while a != b:
            a, n = a + 5, n + 5
            if a % 100 == 60:
                a += 40
        return n
    return max(range(5), key=lambda k: run(*o[k])) + 1

