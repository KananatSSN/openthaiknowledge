"""ข้อ 42 — 30% earn more than Yot, so Yot is at D₇ = 25,000 and Ek earns 15,000 = D₃: 30% earn less.

``total`` and ``above`` are the 40,000 and 30%. ``check`` goes through the pairs in the table."""
PARAMS = {'total': 40000, 'above': 30}
ANSWER = 30
VARIANTS = [{'total': 45000}, {'total': 50000, 'above': 10}, {'total': 45000, 'above': 50}]
TABLE = {1: 10000, 3: 15000, 5: 20000, 7: 25000, 9: 40000}


def solve(total, above):
    pay = total - TABLE[10 - above // 10]
    return next(10 * d for d, v in TABLE.items() if v == pay)


def check(total, above):
    out = [10 * d for d, v in TABLE.items() for e, w in TABLE.items() if v + w == total and 100 - 10 * e == above]
    return out[0] if len(out) == 1 else None
