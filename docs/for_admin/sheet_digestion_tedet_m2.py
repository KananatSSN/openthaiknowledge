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
        {
            'id': 'math.entrance.connect-all-places',
            'kind': 'concept',
            'title': 'นับวิธีสร้างสะพานให้น้อยที่สุดที่เชื่อมทุกพื้นที่เข้าด้วยกัน',
            'statement': 'พื้นที่ n แห่งต้องใช้สะพานอย่างน้อย n − 1 สะพาน และวิธีที่ใช้ n − 1 สะพานพอดีต้องไม่มีสะพานวนเป็นวง มีทั้งหมด nⁿ⁻² วิธี',
            'steps': [
                'แยกกรณีตามจำนวนสะพานที่ต่อกับแต่ละพื้นที่ เช่น เรียงเป็นแนวเดียว หรือมีพื้นที่หนึ่งเป็นศูนย์กลาง',
                'นับแต่ละกรณีโดยไม่นับซ้ำแล้วรวมกัน',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-geometry': [
        {
            'id': 'math.entrance.rolling-polygon-path',
            'kind': 'concept',
            'title': 'ทางเดินของจุดยอดเมื่อรูปหลายเหลี่ยมพลิกไปบนเส้นตรง',
            'statement': 'ทุกครั้งที่พลิก จุดยอดเคลื่อนที่บนส่วนโค้งของวงกลมที่มีจุดหมุนเป็นศูนย์กลาง และรัศมีเท่ากับระยะจากจุดหมุนถึงจุดยอดนั้น',
            'steps': [
                'หาระยะจากจุดหมุนแต่ละครั้งถึงจุดที่ติดตาม',
                'คูณรัศมีกับมุมที่หมุนเพื่อหาความยาวส่วนโค้งแล้วรวมทุกส่วน',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.least-total-distance',
            'kind': 'concept',
            'title': 'จุดที่ผลรวมระยะทางไปยังจุดยอดทั้งสามของรูปสามเหลี่ยมน้อยที่สุด',
            'statement': 'เมื่อทุกมุมของรูปสามเหลี่ยมเล็กกว่า 120° การหมุนรูปรอบจุดยอดหนึ่ง 60° เปลี่ยนผลรวมของระยะทั้งสามเป็นเส้นหักเส้นเดียว ผลรวมน้อยที่สุดเท่ากับความยาวของส่วนของเส้นตรงที่เชื่อมปลายทั้งสอง',
            'steps': [
                'หมุนรูปรอบจุดยอดหนึ่ง 60° ให้ระยะทั้งสามต่อกันเป็นเส้นหัก',
                'หาความยาวของส่วนของเส้นตรงระหว่างปลายทั้งสองด้วยทฤษฎีบทพีทาโกรัส',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.wrapped-thread-sectors',
            'kind': 'concept',
            'title': 'พื้นที่ที่ด้ายตึงกวาดเมื่อพันรอบรูปหลายเหลี่ยม',
            'statement': 'เมื่อพันด้ายตึงรอบรูปหลายเหลี่ยมด้านเท่ามุมเท่า ด้ายกวาดเป็นเซกเตอร์ที่มีมุมเท่ากับมุมภายนอก และรัศมีลดลงเท่ากับความยาวด้านทุกครั้งที่ผ่านจุดยอด',
            'steps': [
                'เขียนรัศมีของแต่ละเซกเตอร์โดยลบความยาวด้านทีละด้านจนด้ายหมด',
                'รวมพื้นที่เซกเตอร์ทุกรูปที่มีมุมเท่ากับ 360° หารด้วยจำนวนด้าน',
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
    '2562 All Star': '''
        entrance.work-backwards-money entrance.triangle-angle-sum entrance.age-fraction-relations
        entrance.composite-solid-surface entrance.rationalize-surds entrance.digit-condition-casework
        entrance.solid-net-folding entrance.scoring-equation entrance.painted-cube-faces entrance.two-event-union
        entrance.range-count-multiples entrance.repeating-decimal-fraction entrance.remainder-conditions
        entrance.gcd-with-remainders entrance.congruent-triangles-area entrance.similar-right-triangles-parallel
        entrance.whole-from-percent entrance.rate-over-time entrance.percent-categories
        entrance.divisor-count-formula entrance.radical-simplify-solve entrance.coordinate-triangle-area
        entrance.ratio-chain-linear-system probability.digit-numbers entrance.polyhedron-euler-count
        entrance.paper-folding entrance.pigeonhole-basic entrance.ratio-chain-parts entrance.powers-of-two-measuring
        entrance.logic-deduction''',
    '2562': '''
        radical.simplify entrance.small-integer-system entrance.factor-theorem-conditions
        entrance.rational-conditions entrance.congruence-reasoning preolympiad.special-products
        entrance.solve-linear-equation entrance.arithmetic-sum preolympiad.special-products
        entrance.exponent-laws-m2 entrance.complete-the-square entrance.transformations-coordinates
        entrance.transformations-coordinates entrance.multi-step-money entrance.ratio-chain-parts
        entrance.hollow-cylinder entrance.composite-solid-surface entrance.integer-bounds-inequalities
        entrance.linear-cost-model entrance.table-reading entrance.tiling-cost-estimate entrance.exponent-laws-m2
        entrance.arithmetic-table-entry entrance.triangle-inequality entrance.arithmetic-sum
        entrance.units-digit-power entrance.difference-of-squares-count entrance.weighted-average
        entrance.congruence-reasoning entrance.program-flow-steps''',
    '2563': '''
        entrance.roots-arithmetic entrance.exponent-laws-m2 entrance.solve-linear-equation entrance.table-reading
        entrance.table-reading entrance.pie-angle-share entrance.pythagoras-figures entrance.composite-solid-surface
        preolympiad.cylinder-volume entrance.absolute-value-statements entrance.units-digit-power
        entrance.rate-over-time entrance.pythagoras-figures entrance.pythagoras-figures
        entrance.markup-then-discount entrance.ratio-chain-parts entrance.composite-solid-surface
        entrance.composite-solid-volume entrance.tank-volume-fraction entrance.counting-arrangements
        entrance.integer-statements entrance.composite-solid-surface entrance.similar-right-triangles-parallel
        entrance.composite-solid-volume entrance.tilted-cylinder-half entrance.composite-solid-surface
        entrance.exponent-laws-m2 set.two-set-word entrance.clock-hands entrance.factor-product-extremes''',
    '2564': '''
        entrance.ratio-chain-parts entrance.roots-arithmetic entrance.triangle-area-ratio entrance.table-reading
        entrance.pictograph-reading entrance.prism-net entrance.integer-statements
        entrance.repeating-decimal-fraction entrance.transformations-coordinates entrance.composite-solid-surface
        preolympiad.cylinder-volume entrance.pythagoras-figures entrance.triangle-area-ratio
        entrance.coordinate-triangle-area entrance.repeating-decimal-fraction entrance.constrained-extremum
        entrance.pythagoras-figures entrance.percent-categories entrance.ratio-chain-parts
        entrance.views-surface-area entrance.solid-net-folding entrance.markup-then-discount
        entrance.fibonacci-like-sum entrance.rectangle-square-area-split entrance.group-ratio-equation
        entrance.exponent-laws-m2 entrance.clock-hands entrance.digit-condition-casework
        entrance.figure-pattern-count entrance.digit-condition-casework''',
    '2565': '''
        entrance.solve-linear-equation entrance.exponent-laws-m2 entrance.exponent-laws-m2 entrance.prism-net
        entrance.polynomial-operations entrance.table-reading radical.simplify entrance.congruence-reasoning
        entrance.data-conditions-statistics entrance.trailing-zeros entrance.composite-solid-surface
        entrance.composite-solid-surface entrance.repeating-decimal-fraction counting.adjacency
        entrance.line-through-point entrance.transformations-coordinates entrance.mean-median-mode-conditions
        entrance.pythagoras-figures entrance.pythagoras-figures entrance.weighted-average
        entrance.pythagoras-figures entrance.group-ratio-equation entrance.connect-all-places
        entrance.pie-angle-share entrance.wire-shapes-perimeter entrance.line-through-point
        entrance.rolling-polygon-path entrance.pythagoras-figures entrance.least-total-distance
        entrance.mirror-reflection-unfolding''',
    '2566': '''
        entrance.roots-arithmetic entrance.polyhedron-euler-count entrance.line-through-point
        entrance.repeating-decimal-fraction entrance.percent-categories entrance.pythagoras-figures
        entrance.ratio-power-relations entrance.arc-perimeter entrance.triangle-angle-sum
        entrance.polynomial-operations entrance.rational-conditions entrance.repeating-decimal-fraction
        entrance.compound-deposits entrance.table-reading entrance.mean-total-parts entrance.prism-net
        entrance.fraction-of-remainder entrance.exponent-laws-m2 entrance.rational-conditions
        entrance.count-squares-figure entrance.transformations-coordinates entrance.exponent-laws-m2
        entrance.paper-folding entrance.views-surface-area entrance.geometric-sum-closed-form
        entrance.constrained-extremum entrance.shaded-area-circles entrance.mirror-reflection-unfolding
        entrance.pythagoras-figures entrance.mirror-reflection-unfolding''',
    '2567': '''
        entrance.roots-arithmetic entrance.pythagoras-figures entrance.percent-categories
        entrance.solve-linear-equation entrance.exponent-laws-m2 entrance.rational-conditions
        entrance.group-ratio-equation entrance.ratio-power-relations entrance.repeating-decimal-fraction
        entrance.pythagoras-figures entrance.repeating-decimal-fraction entrance.painted-cube-faces
        entrance.volume-proportion-materials entrance.percent-categories entrance.gcd-spacing
        entrance.periodic-schedule-total entrance.transformations-coordinates entrance.box-surface-from-relations
        entrance.program-flow-steps entrance.difference-of-squares-count entrance.figure-pattern-count
        entrance.percent-categories entrance.pipe-fill-rates entrance.right-triangle-two-heights
        entrance.line-through-point entrance.views-surface-area entrance.pyramid-plane-sections
        entrance.water-level-graph entrance.arc-perimeter entrance.wrapped-thread-sectors''',
    '2568': '''
        entrance.solve-linear-equation entrance.transformations-coordinates entrance.figure-pattern-count
        entrance.repeating-decimal-fraction entrance.legs-count-equation entrance.exponent-laws-m2
        entrance.pythagoras-figures entrance.linear-variation-statements entrance.rational-conditions
        entrance.powers-evaluate entrance.exponent-laws-m2 entrance.transformations-coordinates
        entrance.table-reading entrance.pie-angle-share entrance.composite-solid-surface entrance.hollow-cylinder
        entrance.fraction-of-whole-equation entrance.parallel-angle-chase entrance.mirror-reflection-unfolding
        entrance.coordinate-region-area entrance.repeating-decimal-fraction entrance.percent-after-adding
        entrance.line-through-point entrance.linear-cost-model entrance.pyramid-plane-sections
        entrance.tank-volume-fraction entrance.composite-solid-surface entrance.figure-pattern-count
        entrance.pythagoras-figures entrance.mirror-reflection-unfolding''',
    '2569': '''
        entrance.repeating-decimal-fraction entrance.pythagoras-figures entrance.roots-arithmetic
        preolympiad.cylinder-volume entrance.rate-over-time entrance.multi-step-money entrance.table-reading
        entrance.arithmetic-pattern-term entrance.rational-conditions entrance.percent-categories
        entrance.exponent-laws-m2 entrance.coordinate-region-area entrance.transformations-coordinates
        entrance.fraction-change-system preolympiad.cylinder-volume entrance.table-reading
        entrance.repeating-decimal-fraction entrance.radical-simplify-solve entrance.arithmetic-sum
        entrance.rate-over-time entrance.successive-percent-increase entrance.whole-from-percent
        entrance.repeating-decimal-fraction entrance.tilted-cylinder-half entrance.rational-conditions
        entrance.triangle-area-ratio entrance.percent-categories entrance.tiling-recurrence-count
        entrance.composite-solid-volume entrance.lcm-meeting-time''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ม.2 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
