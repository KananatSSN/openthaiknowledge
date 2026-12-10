"""ข้อ 23 — for five people: bus 2·5·424 + 2·500 = 5240; plane 4 paid tickets 5136 + 200 = 5336; car 880 km × 6 = 5280. The bus is
cheapest, leaving 760 of 6000.

The answer is the money left. ``check`` lists the plans' items."""

PARAMS = {'people': 5, 'budget': 6000, 'bus': (424, 500), 'plane': (1284, 100), 'km': 440, 'per_km': 6}
ANSWER = 760
VARIANTS = [{'budget': 7000}, {'per_km': 5}, {'people': 4}]


def solve(people=5, budget=6000, bus=(424, 500), plane=(1284, 100), km=440, per_km=6):
    bus = 2 * people * bus[0] + 2 * bus[1]
    paid = people - people // 4
    plane = paid * plane[0] + 2 * plane[1]
    car = 2 * km * per_km
    return budget - min(bus, plane, car)


def check(people=5, budget=6000, bus=(424, 500), plane=(1284, 100), km=440, per_km=6):
    plans = []
    plans.append(sum([bus[0]] * people * 2 + [bus[1], bus[1]]))
    tickets = [plane[0] if (i + 1) % 4 else 0 for i in range(people)]
    plans.append(sum(tickets) + plane[1] * 2)
    plans.append(sum(per_km for _ in range(2 * km)))
    return budget - min(plans)
