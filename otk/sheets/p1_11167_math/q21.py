"""ข้อ 21 — กัส eats neither orange nor grape, so mango; ปอง does not eat orange, so grape; บี้ eats the orange (option 1).

Each person has a set of fruits they do not eat. The answer is what `who` eats when each eats a different fruit. ``check`` tries every assignment."""

PARAMS = {'fruits': ['ส้ม', 'มะม่วง', 'องุ่น'], 'nope': {'ปอง': ['ส้ม'], 'กัส': ['ส้ม', 'องุ่น'], 'บี้': []}, 'who': 'บี้'}
ANSWER = "ส้ม"
VARIANTS = [{'who': 'ปอง'}, {'who': 'กัส'}, {'nope': {'ปอง': ['มะม่วง'], 'กัส': ['มะม่วง', 'องุ่น'], 'บี้': []}}]


def solve(fruits=['ส้ม', 'มะม่วง', 'องุ่น'], nope={'ปอง': ['ส้ม'], 'กัส': ['ส้ม', 'องุ่น'], 'บี้': []}, who='บี้'):
    left = dict(nope)
    got = {}
    fruits = list(fruits)
    while left:
        for p, bad in list(left.items()):
            can = [f for f in fruits if f not in bad and f not in got.values()]
            if len(can) == 1:
                got[p] = can[0]
                del left[p]
                break
        else:
            return None
    return got[who]


def check(fruits=['ส้ม', 'มะม่วง', 'องุ่น'], nope={'ปอง': ['ส้ม'], 'กัส': ['ส้ม', 'องุ่น'], 'บี้': []}, who='บี้'):
    from itertools import permutations
    people = list(nope)
    hits = set()
    for perm in permutations(fruits):
        if all(f not in nope[p] for p, f in zip(people, perm)):
            hits.add(dict(zip(people, perm))[who])
    return hits.pop() if len(hits) == 1 else None
