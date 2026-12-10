"""ข้อ 18 — Monday and Wednesday both have 5 pictures (25 cupcakes), so they sold the same (option 3); Thursday sold less than Wednesday and Friday, not Tuesday, sold the most.

The statements are: Thursday sold more than Wednesday; Tuesday sold the most; Monday sold the same as Wednesday. The answer is the 1-based true statement. ``check`` counts cupcakes and ranks the days."""

PARAMS = {'pics': {'จันทร์': 5, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 4, 'ศุกร์': 8}, 'per': 5}
ANSWER = 3
VARIANTS = [{'pics': {'จันทร์': 6, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 6, 'ศุกร์': 8}}, {'pics': {'จันทร์': 6, 'อังคาร': 9, 'พุธ': 5, 'พฤหัสบดี': 4, 'ศุกร์': 8}}, {'pics': {'จันทร์': 4, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}}]


def solve(pics={'จันทร์': 5, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 4, 'ศุกร์': 8}, per=5):
    c = {d: p * per for d, p in pics.items()}
    claims = [c["พฤหัสบดี"] > c["พุธ"], all(c["อังคาร"] > v for d, v in c.items() if d != "อังคาร"), c["จันทร์"] == c["พุธ"]]
    ok = [i + 1 for i, x in enumerate(claims) if x]
    return ok[0] if len(ok) == 1 else None


def check(pics={'จันทร์': 5, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 4, 'ศุกร์': 8}, per=5):
    c = {d: sum(per for _ in range(p)) for d, p in pics.items()}
    ranked = sorted(c, key=lambda d: -c[d])
    claims = [c["พฤหัสบดี"] - c["พุธ"] > 0, ranked[0] == "อังคาร" and c[ranked[0]] > c[ranked[1]], c["จันทร์"] - c["พุธ"] == 0]
    ok = [i + 1 for i, x in enumerate(claims) if x]
    return ok[0] if len(ok) == 1 else None
