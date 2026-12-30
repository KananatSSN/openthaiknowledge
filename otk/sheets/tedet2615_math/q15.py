"""ข้อ 15 — The most liked fruit is the banana, whatever the missing number. The answer is the option number.

``check`` asks which facts the table holds; o lists what each option needs."""
PARAMS = {'o': (('name',), ('fruit', 'girl'), ('fruit', 'number'), ('name', 'number'), ('name',))}
ANSWER = 3
VARIANTS = [{'o': (('name',), ('fruit', 'number'), ('fruit', 'girl'), ('name', 'number'), ('name',))}]


def solve(o=(('name',), ('fruit', 'girl'), ('fruit', 'number'), ('name', 'number'), ('name',))):
    return next(k for k, need in enumerate(o, 1) if set(need) <= {'fruit', 'number'})


def check(o=(('name',), ('fruit', 'girl'), ('fruit', 'number'), ('name', 'number'), ('name',))):
    table = {'fruit': ['mango', 'grape', 'cherry', 'banana', 'melon'], 'number': [8, 3, 4, 10, 30 - 8 - 3 - 4 - 10]}
    assert table['number'].count(max(table['number'])) == 1
    return [all(x in table for x in need) for need in o].index(True) + 1

