"""ข้อ 25 — C has 1,840 · 50% · 50% = 460 deaths. The answer is the option number.

``check`` compares the deaths; o is the order of the printed options."""
PARAMS = {'o': (0, 1, 2, 3, 4)}
ANSWER = 3
VARIANTS = [{'o': (2, 1, 0, 3, 4)}]


def solve(o=(0, 1, 2, 3, 4)):
    d = [n * i * m for n, i, m in ((2400, 10, 70), (2200, 20, 60), (1840, 50, 50), (1200, 80, 40), (2000, 10, 20))]
    return o.index(d.index(max(d))) + 1


def check(o=(0, 1, 2, 3, 4)):
    people, ill, dead = (2400, 2200, 1840, 1200, 2000), (0.1, 0.2, 0.5, 0.8, 0.1), (0.7, 0.6, 0.5, 0.4, 0.2)
    return next(k for k, i in enumerate(o, 1) if sum(people[j] * ill[j] * dead[j] >= people[i] * ill[i] * dead[i] for j in range(5)) == 1)

