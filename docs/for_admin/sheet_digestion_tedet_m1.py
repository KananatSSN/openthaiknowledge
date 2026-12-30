"""Knowledge claims for the TEDET mathematics papers of ม.1 (re-runnable, idempotent).

``mathematics/level/secondary-*/*-TEDET*.pdf``, claimed by their exam tag ``TEDET คณิตศาสตร์ ม.1 (year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_m1.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {
    'entrance-solids': [
        {
            'id': 'math.entrance.solids-of-revolution',
            'kind': 'concept',
            'title': 'ทรงสามมิติที่ได้จากการหมุนรูปในระนาบรอบแกน',
            'statement': 'หน้าตัดที่ตั้งฉากกับแกนหมุนเป็นวงกลมแต่ขนาดอาจต่างกัน ส่วนหน้าตัดที่มีแกนหมุนอยู่ในระนาบเป็นรูปเดิมรวมกับภาพสะท้อนข้ามแกน',
            'steps': [
                'หารัศมีจากระยะที่ห่างจากแกนหมุนและความสูงจากความยาวตามแกน',
                'แยกทรงที่ได้เป็นทรงกระบอก กรวย หรือทรงกลมแล้วหาหน้าตัดหรือปริมาตร',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-circles': [
        {
            'id': 'math.entrance.common-tangents-two-circles',
            'kind': 'concept',
            'title': 'จำนวนเส้นสัมผัสร่วมของวงกลมสองวง',
            'statement': 'วงกลมสองวงที่แยกกันมีเส้นสัมผัสร่วม 4 เส้น สัมผัสกันภายนอกมี 3 เส้น ตัดกันสองจุดมี 2 เส้น สัมผัสกันภายในมี 1 เส้น และวงหนึ่งอยู่ภายในอีกวงไม่มีเลย',
            'steps': [
                'เปรียบเทียบระยะระหว่างจุดศูนย์กลางกับผลบวกและผลต่างของรัศมี',
                'วงกลมที่รัศมีเท่ากันแต่จุดศูนย์กลางต่างกันสัมผัสกันภายในไม่ได้',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-functions': [
        {
            'id': 'math.entrance.motion-graph-reading',
            'kind': 'concept',
            'title': 'อ่านการเคลื่อนที่จากกราฟกับเวลา',
            'statement': 'กราฟระยะทางกับเวลาบอกอัตราเร็วด้วยความชัน ช่วงแนวนอนคือหยุดนิ่ง ส่วนกราฟอัตราเร็วกับเวลาที่เป็นแนวนอนคือเคลื่อนที่ด้วยอัตราเร็วคงที่',
            'steps': [
                'ดูว่าแกนตั้งเป็นระยะทางหรืออัตราเร็ว',
                'แปลความชันของแต่ละช่วงแล้วเทียบกับเหตุการณ์',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-geometry': [
        {
            'id': 'math.entrance.plot-point-coordinates',
            'kind': 'concept',
            'title': 'อ่านพิกัดของจุดบนตารางจากจุดกำเนิด',
            'statement': 'พิกัด (x, y) บอกระยะตามแนวนอนแล้วตามแนวตั้งจากจุดกำเนิด ทางขวาและด้านบนเป็นบวก ทางซ้ายและด้านล่างเป็นลบ',
            'steps': [
                'นับช่องจากแกน Y ไปถึงจุดเพื่อหา x',
                'นับช่องจากแกน X ไปถึงจุดเพื่อหา y',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.rolling-die-grid',
            'kind': 'concept',
            'title': 'กลิ้งลูกเต๋าไปบนตาราง',
            'statement': 'เมื่อกลิ้งลูกเต๋าไปทางขวาหนึ่งช่อง หน้าที่เคยอยู่ทางซ้ายจะขึ้นมาอยู่ด้านบน และหน้าบนเดิมไปอยู่ทางขวา ส่วนหน้าที่หันไปด้านหน้าและด้านหลังไม่เปลี่ยน',
            'steps': [
                'จดตัวเลขของหน้าบน หน้าทางขวา และหน้าด้านหลัง หน้าตรงข้ามได้จากผลบวก 7',
                'เปลี่ยนตัวเลขทั้งสามทีละช่องตามทิศที่กลิ้ง',
                'การกลิ้งทิศเดิม 4 ช่องทำให้ลูกเต๋ากลับมาเหมือนเดิม จึงข้ามได้',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.compass-arc-centres',
            'kind': 'concept',
            'title': 'หาจุดศูนย์กลางของส่วนโค้งที่ใช้สร้างรูปด้วยวงเวียน',
            'statement': 'ส่วนโค้งทุกส่วนมาจากวงกลมหนึ่งวง จุดศูนย์กลางอยู่ห่างจากทุกจุดบนส่วนโค้งเท่ากัน',
            'steps': [
                'ต่อส่วนโค้งให้เห็นว่าส่วนใดเป็นวงกลมเดียวกัน',
                'หาจุดที่อยู่ห่างจากส่วนโค้งนั้นเท่ากัน',
                'นับจุดที่ต่างกัน วงกลมร่วมศูนย์กลางนับเพียงจุดเดียว',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-primary-gcd-lcm': [
        {
            'id': 'math.entrance.euclid-square-cutting',
            'kind': 'concept',
            'title': 'ตัดรูปสี่เหลี่ยมผืนผ้าเป็นรูปสี่เหลี่ยมจัตุรัสที่ใหญ่ที่สุดซ้ำ ๆ',
            'statement': 'จำนวนรูปสี่เหลี่ยมจัตุรัสแต่ละขนาดคือผลหารในขั้นตอนวิธีของยุคลิด และด้านของรูปที่เล็กที่สุดคือ ห.ร.ม. ของความยาวด้านทั้งสอง',
            'steps': [
                'หารด้านยาวด้วยด้านสั้น ผลหารคือจำนวนรูปและเศษคือด้านที่เหลือ',
                'ทำซ้ำกับด้านสั้นและเศษจนเศษเป็น 0',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-number-theory': [
        {
            'id': 'math.entrance.repunit-products',
            'kind': 'concept',
            'title': 'ผลคูณกับจำนวนที่ทุกหลักเป็น 1',
            'statement': 'คูณจำนวนที่ทุกหลักเป็น 1 ด้วยจำนวนที่ใกล้ 10 หรือ 200 ได้ง่ายเมื่อเขียนตัวคูณเป็นผลต่าง เช่น 199 = 200 − 1 และ 9 = 10 − 1 แล้วลบกันทีละหลัก',
            'steps': [
                'เขียนตัวคูณเป็นผลต่างของจำนวนที่คูณง่าย',
                'ลบกันแล้วดูแบบรูปของเลขโดดจากกรณีที่มีหลักน้อย ๆ',
                'นับเลขโดดแต่ละชนิดหรือหาผลบวกของเลขโดด',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.least-multiplier-power',
            'kind': 'concept',
            'title': 'ตัวคูณที่น้อยที่สุดที่ทำให้เป็นกำลังสองหรือกำลังสาม',
            'statement': 'จำนวนนับเป็นกำลังสอง (กำลังสาม) เมื่อเลขชี้กำลังของตัวประกอบเฉพาะทุกตัวหารด้วย 2 (ด้วย 3) ลงตัว ตัวคูณที่น้อยที่สุดคือผลคูณของตัวประกอบเฉพาะที่ยังขาด',
            'steps': [
                'แยกจำนวนที่กำหนดเป็นผลคูณของกำลังของจำนวนเฉพาะ',
                'ดูว่าเลขชี้กำลังแต่ละตัวขาดอีกเท่าไรจึงหารด้วย 2 หรือ 3 ลงตัว',
                'คูณตัวประกอบเฉพาะที่ขาดเข้าด้วยกัน',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-counting': [
        {
            'id': 'math.entrance.dictionary-order-rank',
            'kind': 'concept',
            'title': 'ลำดับที่ของคำเมื่อเรียงแบบพจนานุกรม',
            'statement': 'ลำดับที่ของคำเท่ากับจำนวนคำที่มาก่อนบวก 1 โดยนับคำที่มาก่อนทีละตำแหน่งจากซ้ายไปขวา',
            'steps': [
                'ที่แต่ละตำแหน่งนับตัวอักษรที่ยังไม่ใช้ซึ่งมาก่อนตัวที่อยู่ตรงนั้น',
                'คูณด้วยจำนวนวิธีเรียงตัวอักษรที่เหลือ',
                'รวมทุกตำแหน่งแล้วบวก 1',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
}

# year of the test -> unit(s) of the items in order, without ``math.``
OWN = {
    '2557': '''
        entrance.number-base-codes entrance.arithmetic-pattern-term entrance.ratio-chain-parts
        entrance.fraction-of-remainder entrance.exponent-expression-square entrance.gcd-lcm-statements
        entrance.absolute-value-statements entrance.solids-of-revolution entrance.shaded-area-circles
        entrance.order-of-operations-nested entrance.venn-region-counts entrance.ratio-chain-parts
        entrance.dice-sum-probability entrance.arithmetic-pattern-term set.two-set-word
        entrance.composite-solid-surface entrance.order-of-operations-nested entrance.gcd-with-remainders
        entrance.count-triangles-figure entrance.solids-of-revolution entrance.lcm-meeting-time
        entrance.remainder-conditions entrance.exponent-laws-m2 entrance.fraction-of-remainder
        entrance.rate-over-time entrance.rational-conditions entrance.divisor-count-formula
        entrance.range-count-multiples entrance.work-rate-people entrance.number-triple-conditions''',
    '2558': '''
        entrance.range-count-multiples entrance.gcd-lcm-statements entrance.number-base-codes
        entrance.order-of-operations-nested entrance.solid-net-folding entrance.polynomial-operations
        entrance.whole-from-percent entrance.solve-linear-equation entrance.fraction-of-whole-equation
        entrance.percent-categories entrance.number-base-codes entrance.composite-squares-area
        entrance.additive-multiplicative-inverse entrance.figure-pattern-count entrance.small-integer-system
        entrance.dilution entrance.distinct-digit-numbers entrance.triangle-area-ratio entrance.defined-operation
        set.two-set-word entrance.counting-arrangements entrance.rational-conditions entrance.rate-over-time
        entrance.clock-elapsed-time entrance.inverse-variation entrance.cryptarithm-digits
        entrance.number-base-codes entrance.views-surface-area entrance.triangle-area-ratio
        entrance.row-pattern-position''',
    '2559': '''
        entrance.periodic-schedule-total entrance.compare-fraction-expressions entrance.gcd-lcm-statements
        entrance.multi-step-money entrance.latin-square-fill entrance.euclid-square-cutting
        entrance.inequality-bounds entrance.triangle-angle-sum entrance.composite-squares-area
        entrance.composite-solid-volume entrance.polygon-diagonals-angle-sum entrance.pipe-fill-rates
        entrance.solids-of-revolution entrance.pyramid-plane-sections entrance.rolling-circle-path
        entrance.common-tangents-two-circles entrance.solid-net-folding entrance.views-surface-area
        entrance.divisor-count-formula entrance.digit-condition-casework entrance.count-squares-figure
        set.two-set-word entrance.board-move-count entrance.arithmetic-sum entrance.percent-categories
        entrance.table-reading entrance.assign-names-permutation entrance.rate-over-time entrance.table-reading
        entrance.task-scheduling''',
    '2560': '''
        entrance.divisor-count-formula entrance.rate-over-time entrance.powers-evaluate entrance.table-reading
        entrance.multiplier-pattern-terms entrance.triangle-inequality entrance.logic-deduction
        entrance.arithmetic-pattern-term entrance.solve-linear-equation entrance.table-reading
        entrance.exponent-expression-square entrance.remainder-conditions entrance.gcd-spacing entrance.magic-square
        entrance.solid-lines-planes entrance.periodic-schedule-total entrance.figure-pattern-count
        entrance.count-squares-figure entrance.fraction-of-remainder entrance.heading-turns entrance.arithmetic-sum
        entrance.table-reading entrance.digit-position-sequence entrance.gcd-spacing entrance.round-robin-points
        entrance.logic-deduction entrance.inequality-bounds entrance.calendar-weekday entrance.lcm-meeting-time
        entrance.motion-graph-reading''',
    '2561': '''
        entrance.arithmetic-pattern-term entrance.ratio-chain-parts entrance.solve-linear-equation
        entrance.polynomial-operations entrance.gcd-spacing entrance.max-intersections
        entrance.plot-point-coordinates entrance.motion-graph-reading entrance.powers-of-two-measuring
        entrance.grid-path-count entrance.views-surface-area entrance.periodic-schedule-total
        entrance.exponent-laws-compare entrance.distinct-prime-factors entrance.figure-pattern-count
        entrance.coordinate-triangle-area entrance.factor-product-extremes entrance.repeating-decimal-fraction
        entrance.linear-cost-model entrance.logic-deduction entrance.clock-hands entrance.water-level-graph
        entrance.periodic-schedule-total entrance.map-colouring entrance.angle-bisection-construction
        entrance.views-surface-area entrance.number-base-codes entrance.cryptarithm-digits
        entrance.units-digit-power entrance.telescoping-fraction-sum''',
    '2562 All Star': '''
        entrance.cryptarithm-digits entrance.repunit-products entrance.dilution entrance.painted-cube-faces
        entrance.line-through-point entrance.trailing-zeros entrance.lcm-meeting-time entrance.triangle-angle-sum
        entrance.paper-folding entrance.polyhedron-euler-count entrance.congruence-reasoning
        entrance.remainder-conditions entrance.figure-pattern-count entrance.table-reading entrance.rate-over-time
        entrance.mean-adjust-total entrance.distinct-digit-numbers entrance.percent-change-count
        entrance.legs-count-equation entrance.rate-over-time entrance.defined-operation
        entrance.congruence-reasoning entrance.scoring-equation entrance.gcd-spacing entrance.shaded-area-circles
        entrance.grid-pattern-relation entrance.polygon-diagonals-angle-sum entrance.two-event-union
        entrance.triangle-area-ratio entrance.arc-perimeter''',
    '2562': '''
        entrance.solve-linear-equation entrance.angle-sum-straight-line entrance.percent-categories
        entrance.volume-proportion-materials entrance.dilution entrance.parallel-angle-chase
        entrance.count-squares-figure entrance.gcd-lcm-statements entrance.shaded-area-circles
        entrance.powers-evaluate entrance.compare-fraction-expressions entrance.painted-cube-faces
        entrance.parallel-angle-chase entrance.percent-categories entrance.fraction-of-whole-equation
        entrance.compound-deposits entrance.arc-perimeter entrance.stacked-blocks-volume entrance.heading-turns
        entrance.shaded-area-circles entrance.figure-pattern-count entrance.venn-region-counts
        entrance.percent-change-count entrance.exponent-laws-m2 entrance.absolute-value-statements
        entrance.toggle-divisor-cards entrance.fraction-array-pattern entrance.cryptarithm-digits
        entrance.defined-operation entrance.primes-in-range''',
    '2563': '''
        entrance.magic-square entrance.arithmetic-pattern-term entrance.order-of-operations-nested
        entrance.compare-fraction-expressions entrance.composite-squares-area entrance.views-surface-area
        entrance.polygon-diagonals-angle-sum entrance.exponent-expression-square entrance.mixed-operations
        entrance.counting-arrangements entrance.right-triangle-two-heights entrance.paper-folding
        entrance.views-surface-area entrance.table-reading entrance.percent-categories entrance.chart-two-series
        entrance.percent-change-count entrance.small-integer-system entrance.exponent-expression-square
        entrance.trailing-zeros entrance.divisor-count-formula entrance.composite-solid-volume
        entrance.figure-pattern-count entrance.magic-square entrance.exponent-laws-m2
        entrance.periodic-schedule-total entrance.nested-tangent-circles entrance.rolling-circle-path
        entrance.dictionary-order-rank entrance.repunit-products''',
    '2564': '''
        entrance.order-of-operations-nested entrance.solve-linear-equation entrance.exponent-laws-statements
        entrance.circle-scale-area entrance.pie-angle-share entrance.ratio-chain-parts
        entrance.wire-shapes-perimeter entrance.composite-solid-volume entrance.table-reading
        entrance.views-surface-area entrance.staircase-perimeter entrance.paper-folding entrance.scoring-equation
        entrance.polygon-diagonals-angle-sum entrance.triangle-inequality entrance.views-surface-area
        entrance.factor-product-extremes entrance.units-digit-power entrance.painted-cube-faces
        entrance.counting-arrangements entrance.triangle-area-ratio entrance.solids-of-revolution
        entrance.polygon-diagonals-angle-sum entrance.solid-net-folding entrance.figure-pattern-count
        entrance.exponent-laws-compare entrance.range-count-multiples entrance.small-integer-system
        entrance.chord-angle-chase entrance.calendar-weekday''',
    '2565': '''
        entrance.arithmetic-sum entrance.divisor-count-formula entrance.table-reading
        entrance.similar-triangles-ratio entrance.mean-total-parts entrance.polygon-diagonals-angle-sum
        entrance.arc-perimeter entrance.dilution entrance.composite-solid-surface entrance.digit-condition-casework
        entrance.defined-operation entrance.shaded-area-circles entrance.pictograph-reading
        entrance.percent-categories entrance.primes-in-range entrance.fraction-of-whole-equation
        entrance.calendar-weekday entrance.chart-two-series entrance.difference-of-squares-count
        entrance.ratio-chain-parts entrance.fibonacci-like-sum entrance.distinct-prime-factors
        entrance.program-flow-steps entrance.figure-pattern-count entrance.alloy-percent entrance.views-surface-area
        entrance.successive-percent-increase entrance.parallel-angle-chase entrance.triangle-angle-sum
        entrance.shaded-area-circles''',
    '2566': '''
        entrance.integer-bounds-inequalities entrance.table-reading entrance.least-multiplier-power
        entrance.additive-multiplicative-inverse entrance.figure-pattern-count entrance.mean-total-parts
        entrance.powers-evaluate entrance.square-circle-radius entrance.composite-squares-area
        entrance.triangle-angle-sum entrance.powers-evaluate entrance.program-flow-steps
        entrance.composite-squares-area entrance.triangle-angle-sum entrance.periodic-schedule-total
        entrance.linear-cost-model entrance.percent-categories entrance.polygon-diagonals-angle-sum
        entrance.paper-folding entrance.shaded-area-circles entrance.views-surface-area entrance.shaded-area-circles
        entrance.linear-cost-model entrance.composite-squares-area entrance.similar-triangles-ratio
        entrance.water-level-graph entrance.unit-fraction-sum entrance.rolling-polygon-path
        entrance.number-triple-conditions entrance.distinct-prime-factors''',
    '2567': '''
        entrance.paper-folding entrance.defined-operation entrance.percent-categories
        entrance.least-multiplier-power entrance.chart-two-series entrance.meeting-speed-system
        entrance.wire-shapes-perimeter entrance.repeating-decimal-fraction entrance.arithmetic-sum
        entrance.triangle-inequality entrance.views-surface-area entrance.venn-region-counts
        entrance.lcm-meeting-time entrance.telescoping-product entrance.ratio-chain-parts
        entrance.distinct-digit-numbers entrance.number-triple-conditions entrance.views-surface-area
        entrance.shaded-area-circles entrance.count-squares-figure entrance.gcd-spacing entrance.rolling-die-grid
        entrance.divisor-count-formula entrance.fraction-array-pattern entrance.continued-fraction
        entrance.semicircle-tangent-circle entrance.square-points-angle entrance.views-surface-area
        entrance.stacked-blocks-volume entrance.composite-squares-area''',
    '2568': '''
        entrance.integer-expression entrance.integer-bounds-inequalities entrance.compass-arc-centres
        entrance.polygon-diagonals-angle-sum entrance.mean-total-parts entrance.percent-categories
        entrance.polyhedron-euler-count entrance.views-surface-area entrance.percent-categories
        entrance.triangle-angle-sum entrance.solid-lines-planes entrance.polygon-diagonals-angle-sum
        entrance.decimal-expression entrance.logic-deduction entrance.volume-proportion-materials
        entrance.solid-net-folding entrance.chart-two-series entrance.arc-perimeter entrance.logic-deduction
        entrance.views-surface-area entrance.figure-pattern-count entrance.unit-fraction-sum
        entrance.integer-mean-order entrance.shaded-area-circles entrance.periodic-schedule-total
        entrance.small-integer-system entrance.overlap-outline entrance.hexagon-midpoint-triangle
        entrance.integer-expression entrance.shortest-route-network''',
    '2569': '''
        entrance.trailing-zeros entrance.triangle-angle-sum entrance.polyhedron-euler-count
        entrance.defined-operation entrance.solid-net-folding entrance.order-of-operations-nested
        entrance.motion-graph-reading entrance.composite-squares-area entrance.composite-squares-area
        entrance.views-surface-area entrance.solids-of-revolution entrance.percent-categories
        entrance.arithmetic-pattern-term entrance.arithmetic-sum entrance.figure-pattern-count
        entrance.figure-pattern-count entrance.compare-fraction-expressions entrance.polygon-diagonals-angle-sum
        entrance.shaded-area-circles entrance.painted-cube-faces entrance.percent-categories
        entrance.fraction-of-remainder entrance.angle-bisection-construction entrance.cone-from-sector
        entrance.arc-perimeter entrance.decode-from-examples entrance.rolling-circle-path
        entrance.views-surface-area entrance.number-base-codes entrance.digit-condition-casework''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ม.1 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
