"""ข้อ 24 — วิถีพอเพียง: live within income, save regularly, and do not borrow. Each option as (label, income, savings, spending,
borrows): (ก) borrows outside the system; (ข) saves 2,000 and spends ≤ 300 a day (9,000 a month), no debt ✓; (ค) pays fuel by
credit card; (ง) borrows from a friend.

The answer is ('ข',). ``check`` runs each budget for a year and keeps the options that never go into debt and end with savings."""


PARAMS = {"options": (("ก", 15000, 0, 15000, True), ("ข", 17000, 2000, 9000, False), ("ค", 17000, 0, 13000, True), ("ง", 15000, 0, 15000, True))}
ANSWER = ('ข',)
VARIANTS = [{"options": (("ก", 15000, 0, 15000, True), ("ข", 17000, 2000, 9000, False), ("ค", 17000, 1000, 13000, False), ("ง", 15000, 0, 15000, True))}, {"options": (("ก", 15000, 0, 15000, True), ("ข", 17000, 0, 17000, False), ("ค", 17000, 0, 13000, True), ("ง", 15000, 0, 15000, True))}, {"options": (("ก", 15000, 3000, 10000, False), ("ข", 17000, 2000, 9000, False), ("ค", 17000, 0, 13000, True), ("ง", 15000, 0, 15000, True))}]
TOL = 0
NOTE = 'A reasoning item; each option is encoded as income, monthly saving, monthly spending and whether it borrows.'


def solve(options=PARAMS["options"]):
    return tuple(lab for lab, income, save, spend, borrows in options if save > 0 and not borrows and save + spend <= income)


def check(options=PARAMS["options"]):
    keep = []
    for lab, income, save, spend, borrows in options:
        cash, bank, debt = 0.0, 0.0, 0.0
        for _ in range(12):
            cash += income - save - spend
            bank += save
            if borrows:
                debt += 1.0          # any borrowing leaves a debt
            if cash < 0:
                debt -= cash
                cash = 0.0
        if debt == 0 and bank > 0:
            keep.append(lab)
    return tuple(keep)
