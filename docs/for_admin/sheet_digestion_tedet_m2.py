"""Knowledge claims for the TEDET mathematics papers of ม.2 (re-runnable, idempotent).

``mathematics/level/secondary-*/*-TEDET*.pdf``, claimed by their exam tag ``TEDET คณิตศาสตร์ ม.2 (year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_m2.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {
    'entrance-solids': [
        {
            'id': 'math.entrance.polyhedron-euler-count',
            'kind': 'concept',
            'title': 'นับจุดยอด เส้นขอบ และหน้าของทรงหลายหน้า',
            'statement': 'ทรงหลายหน้าที่ไม่มีรูมี v − e + f = 2 และเส้นขอบแต่ละเส้นเป็นด้านร่วมของสองหน้า จำนวนด้านของทุกหน้ารวมกันจึงเท่ากับ 2e',
            'steps': [
                'นับหน้าและจำนวนด้านของแต่ละหน้าจากรูปหรือรูปคลี่',
                'หาจำนวนเส้นขอบจากจำนวนด้านรวมหารด้วย 2',
                'หาจำนวนจุดยอดจาก v = e − f + 2',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.solid-lines-planes',
            'kind': 'concept',
            'title': 'ตำแหน่งสัมพัทธ์ของเส้นขอบและหน้าของทรงสามมิติ',
            'statement': 'เส้นตรงสองเส้นในปริภูมิอาจตัดกัน ขนานกัน หรือไขว้กัน เส้นตรงกับระนาบอาจอยู่ในระนาบ ตัดระนาบ หรือขนานกับระนาบ โดยพิจารณาแนวที่ต่อออกไป',
            'steps': [
                'แยกเส้นที่ตัดกันเมื่อต่อแนวออกไปและเส้นที่ขนานกัน',
                'เส้นที่เหลือเป็นเส้นไขว้กัน',
                'ตรวจทีละหน้าว่าขนานหรือตั้งฉากกับแนวของเส้นขอบ',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-inequalities': [
        {
            'id': 'math.entrance.measurement-bounds',
            'kind': 'concept',
            'title': 'ขอบเขตของค่าที่แท้จริงจากค่าที่วัดโดยประมาณ',
            'statement': 'ค่าที่อ่านจากสเกลซึ่งแบ่งช่องละ d มีค่าที่แท้จริงอยู่ในช่วงตั้งแต่ค่าที่อ่านลบ d/2 แต่น้อยกว่าค่าที่อ่านบวก d/2',
            'steps': [
                'หาความกว้างของช่องหรือหลักที่ปัด',
                'บวกและลบครึ่งช่องเพื่อหาขอบเขต',
                'แปลงขอบเขตเป็นหน่วยที่ถาม',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-counting': [
        {
            'id': 'math.entrance.restricted-turn-route',
            'kind': 'concept',
            'title': 'หาเส้นทางที่เลี้ยวได้ทิศทางเดียว',
            'statement': 'เมื่อเลี้ยวได้ทางเดียว ต้องจำทั้งตำแหน่งและทิศที่กำลังไป ทางแยกเดียวกันที่มาจากคนละทิศมีทางไปต่อไม่เหมือนกัน',
            'steps': [
                'ไล่ทางตรงและทางเลี้ยวที่ทำได้จากทุกตำแหน่งพร้อมทิศทาง',
                'ตรวจทางออกแต่ละทางว่าต้องมาถึงด้วยทิศใด แล้วไล่ย้อนกลับ',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.cheapest-transport',
            'kind': 'concept',
            'title': 'ย้ายของจากหลายต้นทางไปหลายปลายทางให้ค่าใช้จ่ายน้อยที่สุด',
            'statement': 'เมื่อจำนวนที่ต้นทางและปลายทางกำหนดไว้ แผนที่ถูกที่สุดคือแผนที่ไม่มีการสลับการส่งใดทำให้ค่าใช้จ่ายลดลงอีก',
            'steps': [
                'เริ่มจากช่องที่ค่าใช้จ่ายต่อหน่วยต่ำที่สุดและเติมให้มากที่สุด',
                'ทดลองสลับการส่งเป็นวงรอบและคิดผลต่างของค่าใช้จ่าย',
                'หยุดเมื่อไม่มีการสลับใดถูกลง',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
}

# year of the test -> unit(s) of the items in order, without ``math.``
OWN = {
    '2557': '''
        entrance.parallel-angle-chase entrance.percent-categories entrance.repeating-decimal-fraction
        entrance.exponent-laws-m2 entrance.table-reading entrance.polynomial-operations
        secondary3.exact-linear-system entrance.repeating-decimal-fraction entrance.polyhedron-euler-count
        entrance.polynomial-operations entrance.parallel-angle-chase entrance.percent-categories
        entrance.solid-lines-planes secondary3.exact-linear-system entrance.exponent-laws-m2
        entrance.shaded-area-circles entrance.composite-solid-volume entrance.work-rate-people
        entrance.exponent-laws-compare entrance.small-integer-system entrance.composite-solid-volume
        entrance.exponential-system-substitution entrance.rate-over-time entrance.reciprocal-substitution-system
        entrance.coincident-lines entrance.coincident-lines entrance.transformations-coordinates
        entrance.integer-bounds-inequalities entrance.weighted-average preolympiad.triangle-angles''',
    '2558': '''
        entrance.divisor-count-formula entrance.percent-categories entrance.unit-fraction-sum
        entrance.repeating-decimal-fraction entrance.number-base-codes entrance.measurement-bounds
        entrance.triangle-angle-sum entrance.polygon-diagonals-angle-sum entrance.angle-sum-straight-line
        entrance.measurement-bounds entrance.polynomial-operations entrance.polynomial-operations
        entrance.digit-triple-count entrance.composite-solid-volume secondary3.number-story-system
        entrance.ratio-power-relations entrance.rate-over-time entrance.exponential-system-substitution
        entrance.polynomial-operations sequence.patterns entrance.powers-evaluate entrance.trailing-zeros
        entrance.rate-over-time entrance.repeating-decimal-fraction entrance.units-digit-power
        entrance.coincident-lines secondary3.exact-linear-system entrance.inverse-variation
        entrance.remainder-conditions entrance.repeating-decimal-fraction''',
    '2559': '''
        entrance.defined-operation entrance.transformations-coordinates entrance.compare-fraction-expressions
        entrance.composite-solid-surface entrance.dilution entrance.ratio-chain-parts entrance.number-base-codes
        entrance.pie-angle-share entrance.staircase-perimeter entrance.solve-linear-equation entrance.train-passing
        entrance.logic-deduction entrance.prism-net entrance.views-surface-area entrance.clock-hands
        entrance.composite-squares-area entrance.triangle-area-ratio entrance.counting-arrangements
        entrance.remainder-conditions entrance.trailing-zeros entrance.number-triple-conditions
        entrance.arc-perimeter entrance.pairwise-sum-mean entrance.weight-relations entrance.digit-triple-count
        entrance.polygon-diagonals-angle-sum entrance.shaded-area-circles entrance.table-reading
        entrance.circle-scale-area entrance.clock-elapsed-time''',
    '2560': '''
        entrance.percent-categories entrance.shaded-area-circles entrance.transformations-coordinates
        entrance.exponent-laws-m2 entrance.percent-categories entrance.polyhedron-euler-count
        entrance.figure-pattern-count entrance.decode-from-examples entrance.chase-catch-up-time
        entrance.volume-proportion-materials entrance.weight-relations entrance.congruence-reasoning
        entrance.factor-product-extremes entrance.rate-over-time entrance.clock-elapsed-time
        entrance.mean-total-parts entrance.periodic-schedule-total entrance.composite-solid-volume
        entrance.rate-over-time entrance.inverse-variation entrance.grid-pattern-relation
        entrance.fraction-of-remainder entrance.integer-bounds-inequalities entrance.rectangle-square-area-split
        entrance.calendar-weekday entrance.restricted-turn-route entrance.cryptarithm-digits
        entrance.powers-evaluate entrance.cheapest-transport entrance.linear-cost-model''',
    '2561': '''
        entrance.triangle-angle-sum entrance.line-through-point entrance.solve-linear-equation
        entrance.paper-folding entrance.composite-squares-area entrance.polynomial-operations
        entrance.successive-percent-increase entrance.percent-categories entrance.fuel-rate
        entrance.mirror-reflection-unfolding entrance.shaded-area-circles entrance.congruence-reasoning
        entrance.exponent-laws-m2 entrance.reciprocal-power-identity entrance.transformations-coordinates
        entrance.whole-from-percent entrance.defined-operation entrance.weight-relations entrance.percent-categories
        entrance.polyhedron-euler-count entrance.recast-volume-count entrance.pythagoras-figures
        entrance.square-rectangle-area entrance.program-flow-steps entrance.triangle-angle-sum
        preolympiad.which-factor entrance.triangle-inequality entrance.sd-from-deviations
        entrance.periodic-schedule-total entrance.quadratic-substitution-equation''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ม.2 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
