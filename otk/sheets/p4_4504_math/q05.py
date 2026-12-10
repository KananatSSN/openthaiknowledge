"""ข้อ 5 — นิว 1 y 9 m = 21 months, วิว 11 months, มิว 18 months: only "มิว is older than วิว" is true (option 2).

Each child's age is (years, months); each statement is (kind, child[, child]) with kinds lt, gt, max and min. The answer is the 1-based true statement. ``solve`` evaluates the statements directly; ``check`` ranks the children."""

PARAMS = {'ages': {'นิว': (1, 9), 'วิว': (0, 11), 'มิว': (0, 18)}, 'stmts': [('lt', 'นิว', 'มิว'), ('gt', 'มิว', 'วิว'), ('max', 'มิว'), ('gt', 'วิว', 'นิว')]}
ANSWER = 2
VARIANTS = [{'ages': {'นิว': (1, 1), 'วิว': (1, 2), 'มิว': (1, 0)}}, {'ages': {'นิว': (1, 9), 'วิว': (1, 11), 'มิว': (0, 18)}}, {'ages': {'นิว': (1, 7), 'วิว': (1, 11), 'มิว': (1, 6)}}]


def solve(ages={'นิว': (1, 9), 'วิว': (0, 11), 'มิว': (0, 18)}, stmts=[('lt', 'นิว', 'มิว'), ('gt', 'มิว', 'วิว'), ('max', 'มิว'), ('gt', 'วิว', 'นิว')]):
    v = {k: 12 * y + m for k, (y, m) in ages.items()}
    claims = {"lt": lambda a, b: v[a] < v[b], "gt": lambda a, b: v[a] > v[b],
              "max": lambda a: all(v[a] > v[o] for o in v if o != a),
              "min": lambda a: all(v[a] < v[o] for o in v if o != a)}
    ok = [i + 1 for i, (k, *who) in enumerate(stmts) if claims[k](*who)]
    return ok[0] if len(ok) == 1 else None


def check(ages={'นิว': (1, 9), 'วิว': (0, 11), 'มิว': (0, 18)}, stmts=[('lt', 'นิว', 'มิว'), ('gt', 'มิว', 'วิว'), ('max', 'มิว'), ('gt', 'วิว', 'นิว')]):
    v = {}
    for k, (y, m) in ages.items():
        v[k] = m
        for _ in range(y):
            v[k] += 12
    def holds(k, who):
        if k == "lt":
            return v[who[0]] < v[who[1]]
        if k == "gt":
            return v[who[0]] > v[who[1]]
        ranked = sorted(v, key=lambda x: v[x])
        top = ranked[-1] if k == "max" else ranked[0]
        return top == who[0] and sorted(v.values()).count(v[top]) == 1
    ok = [i + 1 for i, (k, *who) in enumerate(stmts) if holds(k, who)]
    return ok[0] if len(ok) == 1 else None
