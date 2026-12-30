"""ข้อ 15 — 72 min apart at 4 min an hour: 18 hours, so 18 min are added to 20.00. The answer is the option number.

``check`` tests each option; g is the gap of 72 min."""
PARAMS = {'g': 72}
ANSWER = 4
VARIANTS = [{'g': 80}]


def solve(g=72):
    return (10, 12, 15, 18, 20).index(g // 4) + 1


def check(g=72):
    ok = []
    for k, m in enumerate((10, 12, 15, 18, 20), 1):
        now = 20 * 60 + m
        hours = now - 20 * 60                    # the slow clock lost 1 min each hour
        if now + 3 * hours == 20 * 60 + g and hours * 60 < now:
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

