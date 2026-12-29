"""ข้อ 42 — ลิง 35, ช้างอย่างเดียว 32 and หมีแต่ไม่ลิง 20 do not overlap and cover everybody who likes something: 87.

``check`` tries every way to fill the diagram."""
PARAMS = {'n': 100}
ANSWER = 13
VARIANTS = [{'n': 105}]


def solve(n=100):
    return n - 35 - 32 - 20


def check(n=100):
    r = set()
    for all3 in range(26):
        for eb in range(26):                    # elephant and bear only
            tb = 25 - 20 - all3                 # bears with monkeys
            b = 20 - eb
            t = 35 - 10 - all3 - tb
            if min(tb, b, t) >= 0 and 32 + 10 + eb + all3 == 50:
                r.add(n - (32 + 10 + eb + all3 + tb + b + t))
    return r.pop() if len(r) == 1 else None
