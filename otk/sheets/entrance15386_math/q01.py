"""ข้อ 1 — b and c are not members of A, so nothing goes out and b comes in.

``check`` builds the sets; {b, c} as a member is not {b, c} as a set."""
PARAMS = {'inner': 'bc'}                        # the last member of A is {b, c}
ANSWER = '1'
VARIANTS = [{'inner': 'c'}]


def solve(inner='bc'):
    return '1' if inner == 'bc' else 'ไม่มี'


def check(inner='bc'):
    a, b, bc = frozenset('a'), frozenset('b'), frozenset('bc')
    A = {'a', a, b, frozenset(inner)}
    left, right = (A - {'b', 'c'}) | {'b'}, (A - {'a', b}) - {'a'}
    truth = (left == {'a', 'b', a, b, bc}, left == {'a', a, b}, right == {bc}, right == {'b', 'c'})
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'
