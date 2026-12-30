"""ข้อ 17 — The sides are 8, 9, 1, 7, 15, 10, 4, 14 and 18.

``check`` tries the living room so that the areas fill the house; a and b are the areas of the dressing room and room 2."""
from math import isqrt

PARAMS = {'a': 64, 'b': 81}
ANSWER = 324
VARIANTS = [{'a': 256, 'b': 324}]


def solve(a=64, b=81):
    dress, two = isqrt(a), isqrt(b)
    store = two - dress
    bath = dress - store
    one = dress + bath
    three = two + store
    laundry = store + three - bath
    return (one + bath - laundry) ** 2


def check(a=64, b=81):
    dress, two = (next(s for s in range(1, 99) if s * s == x) for x in (a, b))
    for living in range(1, 99):
        for one in range(1, 60):
            bath = one - dress
            store = dress - bath
            three = store + two
            laundry = one + bath - living
            kitchen = laundry + three
            width, height = one + dress + two, one + living
            rooms = (living, one, dress, two, bath, store, three, laundry, kitchen)
            if min(rooms) > 0 and dress + store == two and living + kitchen == width and two + three + kitchen == height and sum(r * r for r in rooms) == width * height:
                return living * living

