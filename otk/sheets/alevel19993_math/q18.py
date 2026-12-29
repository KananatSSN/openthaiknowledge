"""ข้อ 18 — Descriptive statistics also sums up quantitative data and includes the least and greatest values; only ค holds.

``claims`` are the three statements as (kind of statistics, what is said of it, claimed true or false).
The answer lists the correct ones. ``check`` strikes out the claims that differ from the definitions."""

PARAMS = {'claims': (('พรรณนา', 'ใช้กับข้อมูลเชิงคุณภาพเท่านั้น', True), ('พรรณนา', 'รวมค่าต่ำสุดและสูงสุด', False),
                     ('อนุมาน', 'สรุปถึงประชากรจากตัวอย่าง', True))}
ANSWER = 'ค'
VARIANTS = [{'claims': (('พรรณนา', 'รวมค่าต่ำสุดและสูงสุด', True), ('อนุมาน', 'สรุปถึงประชากรจากตัวอย่าง', True),
                        ('พรรณนา', 'สรุปถึงประชากรจากตัวอย่าง', True))},
            {'claims': (('พรรณนา', 'ใช้กับข้อมูลเชิงคุณภาพเท่านั้น', False), ('พรรณนา', 'รวมค่าต่ำสุดและสูงสุด', False),
                        ('พรรณนา', 'สรุปถึงประชากรจากตัวอย่าง', False))}]
FACTS = {('พรรณนา', 'ใช้กับข้อมูลเชิงคุณภาพเท่านั้น'): False, ('พรรณนา', 'รวมค่าต่ำสุดและสูงสุด'): True,
         ('พรรณนา', 'สรุปถึงประชากรจากตัวอย่าง'): False, ('อนุมาน', 'สรุปถึงประชากรจากตัวอย่าง'): True}


def solve(claims=PARAMS['claims']):
    return ', '.join(k for k, (kind, said, claimed) in zip('กขค', claims) if FACTS[kind, said] == claimed)


def check(claims=PARAMS['claims']):
    true = {pair for pair, t in FACTS.items() if t}
    left = list('กขค')
    for k, (kind, said, claimed) in zip('กขค', claims):
        if ((kind, said) in true) != claimed:
            left.remove(k)
    return ', '.join(left)
