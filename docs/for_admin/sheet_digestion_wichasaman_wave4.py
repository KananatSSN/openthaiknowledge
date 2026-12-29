"""Knowledge claims for the วิชาสามัญ คณิตศาสตร์ papers, wave 4 (re-runnable, idempotent).

The OneClickMath re-typesets of the last three sittings: Math 1 เม.ย. 2564, Math 1 and Math 2
มี.ค. 2565 (``mathematics/level/upper-secondary/{19980,19981,19991}-*-PDF-30.pdf``).
Every question is claimed by its exam tag, ``วิชาสามัญ คณิตศาสตร์ <1|2> (<sitting>/n)``.

86 of the 90 questions also stand in the Rathcenter chapter worksheets (``กสพท คณิต<1|2> (…)``)
and go to the units that claim those; ``OWN`` maps the other four. The machinery is wave 3's.
"""
import sheet_digestion_wichasaman_wave3 as base

base.PAPERS = [('1', 'เม.ย. 2564'), ('1', 'มี.ค. 2565'), ('2', 'มี.ค. 2565')]

base.NEW_UNITS = {
    'stats-presentation': [
        dict(id='math.stats.data-types', kind='concept',
             title='ชนิดของข้อมูล: ปฐมภูมิ–ทุติยภูมิ และเชิงปริมาณ–เชิงคุณภาพ',
             statement='ข้อมูลปฐมภูมิคือข้อมูลที่ผู้ใช้เก็บเองจากแหล่งโดยตรง ข้อมูลทุติยภูมิคือข้อมูลที่ผู้อื่นเก็บไว้แล้ว; '
                       'ข้อมูลเชิงปริมาณเป็นจำนวนที่ใช้วัดหรือนับและนำไปคำนวณได้อย่างมีความหมาย '
                       'ส่วนตัวเลขที่เป็นเพียงรหัสหรือชื่อ เช่น หมายเลขโทรศัพท์ เป็นข้อมูลเชิงคุณภาพ',
             steps=[],
             sources=[], covered_by=['math.primary_secondary_data_m6', 'math.data_type_classify']),
    ],
}
base.COVER = {}

base.OWN = {
    ('1', 'มี.ค. 2565', 2): 'math.logic.tautology',
    ('1', 'มี.ค. 2565', 13): 'math.sequence.geometric',
    ('2', 'มี.ค. 2565', 13): 'math.stats.data-types',
    ('2', 'มี.ค. 2565', 14): 'math.stats.presentation',
}

if __name__ == '__main__':
    base.main()
