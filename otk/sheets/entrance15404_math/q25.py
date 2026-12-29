"""ข้อ 25 — Every real number is a complex one. ½ is in C ∩ Q; √2 is in R, but not in Q ∪ I; it is in R − I and R − Q as well.

``check`` tests a few numbers of each kind."""
PARAMS = {'joint': 'and'}                       # C ∩ Q = ∅ in statement 1, or C ∩ Q = Q
ANSWER = '2'
VARIANTS = [{'joint': 'equal'}]


def solve(joint='and'):
    return '2' if joint == 'and' else '1, 2'


def check(joint='and'):
    C = {'-3', '0', '7', '1/2', '-5/4', 'sqrt2', 'pi', '2i', '1+i'}
    R = C - {'2i', '1+i'}
    Q = R - {'sqrt2', 'pi'}
    whole = Q - {'1/2', '-5/4'}
    t = (C & Q == (set() if joint == 'and' else Q), R <= C, R == Q | whole, R - whole <= Q, R - Q == whole)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
