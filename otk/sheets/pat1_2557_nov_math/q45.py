"""ข้อ 45 — a(n, 1) = n + 2 and a(n, 2) = 2n + 3, so 2x + 3 = 2557 and x = 1277.

``level`` is the second argument, 2 as printed. ``check`` fills the table row by row from the three rules."""
PARAMS = {'level': 2, 'target': 2557}
ANSWER = 1277
VARIANTS = [{'target': 101}, {'level': 1}, {'level': 3, 'target': 1021}]


def solve(level, target):
    # a(n, 3) = 2ⁿ⁺³ − 3
    return {1: lambda t: t - 2, 2: lambda t: (t - 3) // 2, 3: lambda t: (t + 3).bit_length() - 4}[level](target)


def check(level, target):
    row = [n + 1 for n in range(target + 2)]
    for _ in range(level):
        new = [row[1]]
        while new[-1] < len(row):
            new.append(row[new[-1]])
        row = new
    return row.index(target) if target in row else None
