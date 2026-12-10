"""ข้อ 10 — บิว spends 2 + 5 = 7, นิว 3 + 5 = 8 and จูน 4 + 5 = 9 baht: บิว spends least (option 1).

Each person's purchases are a list of prices. The answer is the person who spends least. ``check`` compares each total with every other."""

PARAMS = {'spend': {'บิว': [2, 5], 'นิว': [3, 5], 'จูน': [4, 5]}}
ANSWER = "บิว"
VARIANTS = [{'spend': {'บิว': [2, 7], 'นิว': [3, 5], 'จูน': [4, 5]}}, {'spend': {'บิว': [2, 5], 'นิว': [3, 5], 'จูน': [1, 5]}}, {'spend': {'บิว': [9], 'นิว': [3, 2], 'จูน': [4, 4]}}]


def solve(spend={'บิว': [2, 5], 'นิว': [3, 5], 'จูน': [4, 5]}):
    t = {k: sum(v) for k, v in spend.items()}
    best = min(t.values())
    hits = [k for k in t if t[k] == best]
    return hits[0] if len(hits) == 1 else None


def check(spend={'บิว': [2, 5], 'นิว': [3, 5], 'จูน': [4, 5]}):
    t = {}
    for k, v in spend.items():
        t[k] = 0
        for p in v:
            t[k] += p
    for k in t:
        if all(t[k] < t[j] for j in t if j != k):
            return k
    return None
