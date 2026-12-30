"""ข้อ 20 — 5 + 5 + 5 + 10 = 25 of the 100 people: 0.25.

``check`` goes through the table; least is the number of side effects asked for."""
PARAMS = {'least': 2}
ANSWER = 0.25
VARIANTS = [{'least': 3}]


def solve(least=2):
    return {1: 100, 2: 25, 3: 10}[least] / 100


def check(least=2):
    table = {'100': 25, '010': 20, '001': 30, '110': 5, '011': 5, '101': 5, '111': 10}
    assert sum(table.values()) == 100
    return sum(n for k, n in table.items() if k.count('1') >= least) / 100
