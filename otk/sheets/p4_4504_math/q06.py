"""ข้อ 6 — เอก 90 min, โอ 1 h 45 min = 105 min, อั้ม 45 min: only "เอก exercised longer than อั้ม" is true (option 3).

Each time is (hours, minutes); each statement is (kind, person[, person]) with kinds lt, gt, max and min. The answer is the 1-based true statement. ``solve`` evaluates the statements directly; ``check`` ranks the people."""

PARAMS = {'times': {'เอก': (0, 90), 'โอ': (1, 45), 'อั้ม': (0, 45)}, 'stmts': [('max', 'เอก'), ('min', 'โอ'), ('gt', 'เอก', 'อั้ม'), ('gt', 'อั้ม', 'โอ')]}
ANSWER = 3
VARIANTS = [{'times': {'เอก': (0, 50), 'โอ': (1, 45), 'อั้ม': (0, 45)}}, {'times': {'เอก': (0, 90), 'โอ': (1, 45), 'อั้ม': (2, 0)}}, {'times': {'เอก': (0, 45), 'โอ': (1, 0), 'อั้ม': (1, 15)}}]


def solve(times={'เอก': (0, 90), 'โอ': (1, 45), 'อั้ม': (0, 45)}, stmts=[('max', 'เอก'), ('min', 'โอ'), ('gt', 'เอก', 'อั้ม'), ('gt', 'อั้ม', 'โอ')]):
    v = {k: 60 * h + m for k, (h, m) in times.items()}
    claims = {"lt": lambda a, b: v[a] < v[b], "gt": lambda a, b: v[a] > v[b],
              "max": lambda a: all(v[a] > v[o] for o in v if o != a),
              "min": lambda a: all(v[a] < v[o] for o in v if o != a)}
    ok = [i + 1 for i, (k, *who) in enumerate(stmts) if claims[k](*who)]
    return ok[0] if len(ok) == 1 else None


def check(times={'เอก': (0, 90), 'โอ': (1, 45), 'อั้ม': (0, 45)}, stmts=[('max', 'เอก'), ('min', 'โอ'), ('gt', 'เอก', 'อั้ม'), ('gt', 'อั้ม', 'โอ')]):
    v = {}
    for k, (h, m) in times.items():
        v[k] = m
        for _ in range(h):
            v[k] += 60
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
