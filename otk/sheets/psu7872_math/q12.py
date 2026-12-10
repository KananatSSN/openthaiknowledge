"""ข้อ 12 — 12,200 g of flour and 3.6 kg of sugar make 15,800 g: 35 bags of 450 g with 50 g left.

The answer is (bags, grams left). ``check`` fills bags one by one."""

PARAMS = {'flour': 12200, 'sugar': 3600, 'bag': 450}
ANSWER = (35, 50)
VARIANTS = [{'sugar': 4000}, {'bag': 500}, {'flour': 10000}]
NOTE = 'The dial is read as 3.6 kg, as the transcript measured it.'


def solve(flour=12200, sugar=3600, bag=450):
    return divmod(flour + sugar, bag)


def check(flour=12200, sugar=3600, bag=450):
    left, n = flour + sugar, 0
    while left >= bag:
        left -= bag
        n += 1
    return (n, left)
