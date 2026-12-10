"""ข้อ 11 — Kaew sells at 9.75 baht, Kae at 15 less 30% = 10.50: buy from Kaew, 0.75 baht cheaper (option recorded as (shop, saving)).

The answer is (shop, saving in baht). ``check`` works in satang."""

PARAMS = {'price': 15.0, 'kaew': 9.75, 'off': 30}
ANSWER = ("Kaew", 0.75)
VARIANTS = [{'off': 40}, {'kaew': 10.0}, {'price': 20.0, 'kaew': 13.0}]


def solve(price=15.0, kaew=9.75, off=30):
    kae = price * (1 - off / 100)
    return ("Kaew", round(kae - kaew, 6)) if kaew < kae else ("Kae", round(kaew - kae, 6))


def check(price=15.0, kaew=9.75, off=30):
    kae = round(price * 100) * (100 - off) // 100
    k = round(kaew * 100)
    return ("Kaew", (kae - k) / 100) if k < kae else ("Kae", (k - kae) / 100)
