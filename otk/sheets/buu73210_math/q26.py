"""ข้อ 26 — ข้อใดไม่ถูกต้อง: (ก) the RMF deduction is capped at 15% of income and 500,000 — true (2560); (ข) funds are professionally
managed with bargaining power — true; (ค) dividends on common shares are taxed (10% withholding) — true; (ง) gains from selling
listed shares are taxed — false: individuals' capital gains on the SET are exempt.

The answer is ('ง',). ``check`` runs a small tax model on 100,000 baht of each kind of income and flags each 'is taxed' claim whose
tax comes out zero."""


PARAMS = {"claims": (("ก", "rmf_cap", True), ("ข", "fund_pro", True), ("ค", "dividend", True), ("ง", "capital_gain", True))}
ANSWER = ('ง',)
VARIANTS = [{"claims": (("ก", "rmf_cap", True), ("ข", "fund_pro", True), ("ค", "dividend", False), ("ง", "capital_gain", True))}, {"claims": (("ก", "rmf_cap", True), ("ข", "fund_pro", True), ("ค", "dividend", True), ("ง", "capital_gain", False))}, {"claims": (("ก", "rmf_cap", False), ("ข", "fund_pro", True), ("ค", "dividend", True), ("ง", "capital_gain", True))}]
TOL = 0
NOTE = 'A reasoning item on Thai personal tax rules (2560): each option is a claim (true or false as printed) about one rule.'

_FACTS = {"rmf_cap": True, "fund_pro": True, "dividend": True, "capital_gain": False}


def solve(claims=PARAMS["claims"]):
    return tuple(lab for lab, key, says in claims if _FACTS[key] != says)


def check(claims=PARAMS["claims"]):
    tax = {"dividend": 100000 * 0.10, "capital_gain": 100000 * 0.0}
    deduction = min(10 ** 7, 0.15 * 10 ** 6, 500000)       # RMF bought without limit, income one million
    truth = {"rmf_cap": deduction == 150000, "fund_pro": True,
             "dividend": tax["dividend"] > 0, "capital_gain": tax["capital_gain"] > 0}
    return tuple(lab for lab, key, says in claims if truth[key] != says)
