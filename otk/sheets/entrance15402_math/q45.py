"""ข้อ 45 — Statistics studies a sample to learn about the whole. 1 leaves out the interpretation; men and women are a division by kind;
marks that are only listed are collected, not analysed; a frequency table is for many data.

``check`` compares each statement with the textbook's rule."""
PARAMS = {'complete': False}                    # statement 1 also names the interpretation
ANSWER = '5'
VARIANTS = [{'complete': True}]


def solve(complete=False):
    return '1, 5' if complete else '5'


def check(complete=False):
    steps = {'collect', 'present', 'analyse', 'interpret'}
    named = {'collect', 'present', 'analyse'} | ({'interpret'} if complete else set())
    divided = {'men and women': 'kind', 'weights': 'amount'}
    done = {'marks listed': 'collect', 'mean found': 'analyse'}
    table_for = 'many'
    learn = ('sample', 'whole')
    t = (named == steps, divided['men and women'] == 'amount', done['marks listed'] == 'analyse', table_for == 'few', learn == ('sample', 'whole'))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
