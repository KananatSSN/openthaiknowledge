"""ข้อ 9 — only ชำนาญ leaves Bangkok before 06.00, at 05.30 (option 1).

The answer is the company whose departure is before the given time. ``check`` compares minutes since midnight."""

PARAMS = {'companies': ['สยาม', 'สมัย', 'ชำนาญ', 'ริมรั้ว', 'นครไทย', 'บางคัน'], 'dep': [(9, 30), (16, 50), (5, 30), (18, 35), (19, 50), (19, 25)], 'before': (6, 0)}
ANSWER = "ชำนาญ"
VARIANTS = [{'dep': [(9, 30), (16, 50), (6, 30), (18, 35), (5, 50), (19, 25)]}, {'before': (5, 0), 'dep': [(9, 30), (16, 50), (5, 30), (18, 35), (4, 50), (19, 25)]}, {'dep': [(4, 30), (16, 50), (7, 30), (18, 35), (19, 50), (19, 25)]}]


def solve(companies=['สยาม', 'สมัย', 'ชำนาญ', 'ริมรั้ว', 'นครไทย', 'บางคัน'], dep=[(9, 30), (16, 50), (5, 30), (18, 35), (19, 50), (19, 25)], before=(6, 0)):
    hits = [c for c, d in zip(companies, dep) if d < before]
    return hits[0] if len(hits) == 1 else None


def check(companies=['สยาม', 'สมัย', 'ชำนาญ', 'ริมรั้ว', 'นครไทย', 'บางคัน'], dep=[(9, 30), (16, 50), (5, 30), (18, 35), (19, 50), (19, 25)], before=(6, 0)):
    hits = [c for c, (h, m) in zip(companies, dep) if h * 60 + m < before[0] * 60 + before[1]]
    return hits[0] if len(hits) == 1 else None
