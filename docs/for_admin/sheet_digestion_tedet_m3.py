"""Knowledge claims for the TEDET mathematics papers of ม.3 (re-runnable, idempotent).

``mathematics/level/secondary-3/*-TEDET*.pdf``, claimed by their exam tag ``TEDET คณิตศาสตร์ ม.3 (year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_m3.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {
    'entrance-geometry': [
        {
            'id': 'math.entrance.rolling-cone-turns',
            'kind': 'concept',
            'title': 'กรวยกลิ้งรอบจุดยอด n รอบแล้วกลับที่เดิม สูงเอียงเป็น n เท่าของรัศมีฐาน',
            'statement': 'เมื่อกรวยกลิ้งบนพื้นโดยมีจุดยอดเป็นจุดหมุน ขอบฐานวาดวงกลมที่มีรัศมีเท่ากับสูงเอียง ถ้ากลิ้ง n รอบแล้วกลับมาที่เดิม จะได้ 2πl = n × 2πr',
            'steps': [
                'เขียนเส้นรอบวงของวงกลมบนพื้นเป็น 2πl',
                'ให้เท่ากับ n × 2πr แล้วหา l หรือ r',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.cylinder-net-path',
            'kind': 'concept',
            'title': 'ระยะทางสั้นที่สุดบนผิวข้างของทรงกระบอกหาได้จากรูปคลี่',
            'statement': 'เมื่อคลี่ผิวข้างของทรงกระบอกเป็นรูปสี่เหลี่ยมผืนผ้า เส้นทางที่สั้นที่สุดเป็นส่วนของเส้นตรง จึงใช้ทฤษฎีบทพีทาโกรัสกับความสูงและความยาวส่วนโค้งของฐาน',
            'steps': [
                'คลี่ผิวข้างแล้วระบุตำแหน่งของจุดทั้งสอง',
                'ใช้ทฤษฎีบทพีทาโกรัสเชื่อมความสูง ส่วนโค้งของฐาน และระยะที่สั้นที่สุด',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.rolling-circle-path',
            'kind': 'concept',
            'title': 'ทางเดินของจุดศูนย์กลางวงกลมที่กลิ้งรอบวงกลมหลายวง',
            'statement': 'เมื่อวงกลมรัศมี r กลิ้งบนวงกลมรัศมี r จุดศูนย์กลางเคลื่อนที่บนส่วนโค้งรัศมี 2r จุดที่เปลี่ยนวงคือจุดที่สัมผัสสองวงพร้อมกัน ซึ่งจุดศูนย์กลางทั้งสามเป็นรูปสามเหลี่ยมด้านเท่า',
            'steps': [
                'หามุมที่จุดศูนย์กลางของส่วนโค้งบนวงกลมแต่ละวงจากรูปสามเหลี่ยมด้านเท่า',
                'รวมความยาวส่วนโค้งรัศมี 2r ทุกส่วน',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.tilted-cylinder-half',
            'kind': 'concept',
            'title': 'น้ำในทรงกระบอกที่เอียงจนผิวน้ำผ่านขอบปากและขอบก้น',
            'statement': 'เมื่อเอียงทรงกระบอกจนผิวน้ำผ่านขอบปากด้านหนึ่งและขอบก้นด้านตรงข้าม ปริมาตรน้ำเป็นครึ่งหนึ่งของความจุ เพราะผิวน้ำแบ่งทรงกระบอกเป็นสองส่วนที่เท่ากันทุกประการ',
            'steps': [
                'เขียนปริมาตรน้ำเป็น ½ × π × r² × h',
                'ให้เท่ากับปริมาตรน้ำที่ทราบ แล้วหาค่าที่ต้องการ',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.sphere-in-cylinder-ratio',
            'kind': 'concept',
            'title': 'ทรงกลมที่บรรจุพอดีในทรงกระบอก มีปริมาตรเป็น 2/3 ของทรงกระบอก',
            'statement': 'ถ้าทรงกลมรัศมี r บรรจุพอดีในทรงกระบอกรัศมี r สูง 2r ปริมาตรทรงกลมต่อทรงกระบอกเป็น 2 : 3 และพื้นที่ผิวทรงกลม 4πr² เท่ากับพื้นที่ผิวข้างของทรงกระบอก',
            'steps': [
                'เขียนความสูงของทรงกระบอกเป็น 2r ต่อทรงกลมหนึ่งลูก',
                'เทียบ (4/3)πr³ กับ 2πr³ หรือใช้พื้นที่ผิว 4πr²',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.centroid-area-ratios',
            'kind': 'concept',
            'title': 'พื้นที่และระยะที่เกิดจากจุดเซนทรอยด์',
            'statement': 'เส้นมัธยฐานสามเส้นแบ่งรูปสามเหลี่ยมเป็นหกส่วนที่มีพื้นที่เท่ากัน และจุดเซนทรอยด์มีพิกัดเป็นค่าเฉลี่ยของพิกัดจุดยอดทั้งสาม',
            'steps': [
                'นับจำนวนส่วนที่มีพื้นที่หนึ่งในหกซึ่งประกอบเป็นรูปที่ต้องการ',
                'ถ้ามีเซนทรอยด์หลายจุด ให้เขียนพิกัดเป็นค่าเฉลี่ยแล้วหาความกว้างและความสูง',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.triangle-centre-angles',
            'kind': 'concept',
            'title': 'มุมที่จุดศูนย์กลางวงกลมแนบในและวงกลมล้อมรอบ',
            'statement': 'จุดศูนย์กลางวงกลมแนบในอยู่บนเส้นแบ่งครึ่งมุมทั้งสาม ส่วนจุดศูนย์กลางวงกลมล้อมรอบอยู่ห่างจากจุดยอดเท่ากัน จึงเกิดรูปสามเหลี่ยมหน้าจั่ว',
            'steps': [
                'วงกลมแนบใน: แบ่งครึ่งมุมที่จุดยอด แล้วใช้มุมภายนอกของรูปสามเหลี่ยม',
                'วงกลมล้อมรอบ: หามุมที่จุดศูนย์กลางจากรูปสามเหลี่ยมหน้าจั่ว แล้วใช้มุมในส่วนโค้งเป็นครึ่งหนึ่ง โดยดูว่าจุดศูนย์กลางอยู่ข้างใดของด้าน',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.angle-bisector-ratio',
            'kind': 'concept',
            'title': 'เส้นแบ่งครึ่งมุมแบ่งด้านตรงข้ามตามอัตราส่วนของด้านประกอบมุม',
            'statement': 'เส้นแบ่งครึ่งมุม A ทั้งภายในและภายนอกตัดเส้นตรง BC ที่จุดซึ่งมีระยะถึง B ต่อระยะถึง C เท่ากับ AB ต่อ AC',
            'steps': [
                'แบ่ง BC ภายในตามอัตราส่วน AB : AC',
                'ให้จุดตัดภายนอกห่างจาก C เท่ากับ x แล้วแก้ (BC + x) : x = AB : AC',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.cevian-crossing-ratio',
            'kind': 'concept',
            'title': 'อัตราส่วนที่ส่วนของเส้นตรงจากจุดยอดตัดกันในรูปสามเหลี่ยม',
            'statement': 'เมื่อรู้อัตราส่วนที่จุดปลายแบ่งด้าน อัตราส่วนที่จุดตัดหาได้จากการลากเส้นขนานหรือทฤษฎีบทเมเนลอส และอัตราส่วนพื้นที่ได้จากอัตราส่วนของด้านที่มีมุมร่วมกัน',
            'steps': [
                'หาอัตราส่วนที่จุดตัดแบ่งส่วนของเส้นตรงแต่ละเส้น',
                'รวมอัตราส่วนบนเส้นเดียวกันให้มีผลรวมเท่ากัน',
                'พื้นที่ของรูปที่มีมุมร่วมเท่ากับผลคูณของอัตราส่วนของสองด้าน',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.cover-with-circles',
            'kind': 'concept',
            'title': 'ใช้วงกลมคลุมรูปสี่เหลี่ยมผืนผ้าด้วยราคาต่ำที่สุด',
            'statement': 'วงกลมหนึ่งวงคลุมขอบของรูปได้ยาวไม่เกินค่าหนึ่ง จึงบอกได้ว่าแบบที่ถูกกว่าใช้ไม่ได้ แล้วแสดงการจัดวางที่ใช้ได้จริง',
            'steps': [
                'หาความยาวของขอบที่วงกลมแต่ละขนาดคลุมได้มากที่สุด',
                'ตัดแบบที่คลุมขอบทั้งหมดไม่ได้ออก',
                'จัดวางแบบที่ถูกที่สุดที่เหลือ และตรวจจุดที่มุมกับรอยต่อ',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-polynomials-m2': [
        {
            'id': 'math.entrance.complete-the-square',
            'kind': 'procedure',
            'title': 'จัดพหุนามดีกรีสองให้เป็นกำลังสองสมบูรณ์',
            'statement': 'x² + 2px + q = (x + p)² + (q − p²) พหุนามเป็นกำลังสองสมบูรณ์เมื่อ q = p² และช่วยคำนวณค่าที่ x = −p + √r ได้ทันที',
            'steps': [
                'ดึงสัมประสิทธิ์ของ x² แล้วหาครึ่งหนึ่งของสัมประสิทธิ์ของ x',
                'เขียนเป็นกำลังสองบวกค่าคงตัว',
                'เทียบค่าคงตัว หรือแทน x + p ด้วยราก',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.prime-value-factoring',
            'kind': 'procedure',
            'title': 'พหุนามที่แยกตัวประกอบได้มีค่าเป็นจำนวนเฉพาะ',
            'statement': 'ถ้าค่าของผลคูณของจำนวนเต็มสองจำนวนเป็นจำนวนเฉพาะ จำนวนหนึ่งต้องเป็น 1 หรือ −1',
            'steps': [
                'แยกตัวประกอบของพหุนาม',
                'ให้ตัวประกอบแต่ละตัวเท่ากับ 1 และ −1',
                'ตรวจว่าตัวประกอบอีกตัวทำให้ผลคูณเป็นจำนวนเฉพาะ',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-real-numbers': [
        {
            'id': 'math.entrance.integer-and-fractional-part',
            'kind': 'procedure',
            'title': 'ส่วนจำนวนเต็มและส่วนทศนิยมของจำนวนอตรรกยะ',
            'statement': 'จำนวนจริง x เขียนได้แบบเดียวเป็น n + a โดยที่ n เป็นจำนวนเต็มและ 0 ≤ a < 1 ดังนั้น a = x − n',
            'steps': [
                'ประมาณรากเพื่อหาจำนวนเต็ม n',
                'แทน a ด้วย x − n โดยยังเก็บรากไว้',
                'จัดรูปนิพจน์ก่อนประมาณค่า',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-word-systems': [
        {
            'id': 'math.entrance.moving-stairs-speed',
            'kind': 'procedure',
            'title': 'เดินตามและสวนทางบันไดเลื่อน',
            'statement': 'เมื่อเดินตามทาง อัตราเร็วรวมเป็นผลบวก เมื่อเดินสวนทางเป็นผลต่าง ให้ระยะทางทั้งหมดเป็น 1 แล้วอัตราเร็วเป็นส่วนกลับของเวลา',
            'steps': [
                'เขียน u + e และ u − e เป็นส่วนกลับของเวลา',
                'บวกหรือลบสมการเพื่อหาอัตราเร็วของคนและของบันได',
                'เวลาที่ต้องการเป็นส่วนกลับของอัตราเร็ว',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-counting': [
        {
            'id': 'math.entrance.steps-of-one-or-two',
            'kind': 'concept',
            'title': 'นับวิธีขึ้นบันไดทีละหนึ่งหรือสองขั้น',
            'statement': 'จำนวนวิธีขึ้นบันได n ขั้นเท่ากับจำนวนวิธีของ n − 1 ขั้นรวมกับของ n − 2 ขั้น เพราะก้าวสุดท้ายเป็นหนึ่งหรือสองขั้น',
            'steps': [
                'เริ่มจาก 1 ขั้นมี 1 วิธี และ 2 ขั้นมี 2 วิธี',
                'บวกสองจำนวนก่อนหน้าไปเรื่อย ๆ จนถึงขั้นที่ต้องการ',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.program-flow-steps',
            'kind': 'concept',
            'title': 'ทำตามผังการทำงานของโปรแกรมทีละขั้นจนได้ผลลัพธ์',
            'statement': 'ผังการทำงานบอกลำดับการคำนวณ เงื่อนไข และการวนกลับ ผลลัพธ์ของแต่ละขั้นเป็นข้อมูลเข้าของขั้นถัดไป',
            'steps': [
                'คำนวณตามลูกศรทีละขั้นและจดค่าที่ได้',
                'ตรวจเงื่อนไขทุกครั้งก่อนเลือกว่าจะวนกลับหรือแสดงผลลัพธ์',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.parallel-tasks-time',
            'kind': 'concept',
            'title': 'เวลาน้อยที่สุดของงานที่บางส่วนทำพร้อมกันได้',
            'statement': 'งานที่ทำพร้อมกันใช้เวลาเท่ากับงานที่นานที่สุด ส่วนงานที่ต้องรอกันให้นำเวลามาบวกกัน',
            'steps': [
                'แยกว่างานใดทำพร้อมกันและงานใดต้องทำต่อกัน',
                'เลือกเวลาที่นานที่สุดในกลุ่มที่ทำพร้อมกัน แล้วบวกกับงานที่ทำต่อกัน',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.lattice-points-lengths',
            'kind': 'concept',
            'title': 'นับจุดพิกัดจำนวนเต็มหรือความยาวระหว่างจุดบนตาราง',
            'statement': 'จุดที่มีพิกัดเป็นจำนวนเต็มในบริเวณหนึ่งนับได้ทีละแนว และความยาวระหว่างจุดบนตารางคือ √(a² + b²) เมื่อ a และ b เป็นจำนวนเต็ม',
            'steps': [
                'ไล่ค่า x ทีละค่าแล้วนับ y ที่ใช้ได้ หรือไล่ค่า a และ b',
                'ตัดจุดบนขอบหรือความยาวที่ซ้ำกันออก',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.flow-splitting',
            'kind': 'procedure',
            'title': 'การแบ่งจำนวนรถเท่า ๆ กันที่ทางแยก',
            'statement': 'จำนวนที่เข้าทางแยกเท่ากับจำนวนที่ออก และเมื่อเลือกได้สองทาง แต่ละทางได้ครึ่งหนึ่ง จำนวนที่ออกทุกประตูรวมกันเท่ากับจำนวนที่เข้า',
            'steps': [
                'เรียงทางแยกตามทิศทางการเดินรถ',
                'รวมจำนวนที่เข้ามาทุกทางก่อนแบ่งครึ่ง',
                'ตรวจว่าผลรวมที่ทางออกเท่ากับจำนวนเริ่มต้น',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.average-of-neighbours',
            'kind': 'concept',
            'title': 'จำนวนที่เท่ากับค่าเฉลี่ยของจำนวนที่อยู่ติดกัน',
            'statement': 'ถ้าทุกจำนวนในโครงข่ายที่เชื่อมถึงกันเท่ากับค่าเฉลี่ยของจำนวนที่ติดกัน ทุกจำนวนต้องเท่ากัน เพราะจำนวนที่มากที่สุดเป็นค่าเฉลี่ยได้เมื่อจำนวนรอบข้างเท่ากับมัน',
            'steps': [
                'พิจารณาจำนวนที่มากที่สุด',
                'สรุปว่าจำนวนที่ติดกันเท่ากับจำนวนนั้น และต่อไปจนครบทุกจุด',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
}

# year of the test -> unit(s) of the items in order, without ``math.``
OWN = {
    '2557': '''
        entrance.roots-arithmetic radical.simplify radical.simplify entrance.polynomial-operations
        preolympiad.which-factor preolympiad.special-products entrance.counting-arrangements probability.classical
        entrance.integer-statements entrance.centroid-area-ratios entrance.ratio-chain-parts
        entrance.pythagoras-figures entrance.rationalize-surds entrance.rationalize-surds
        preolympiad.special-products probability.complement probability.classical entrance.triangle-centre-angles
        entrance.triangle-centre-angles entrance.similar-right-triangles-parallel
        entrance.integer-and-fractional-part entrance.prime-value-factoring probability.ordered-pairs
        entrance.similar-triangles-ratio entrance.angle-bisector-ratio entrance.consecutive-product-plus-one
        entrance.integer-fraction-pairs probability.draw-together preolympiad.triangle-angles
        entrance.cevian-crossing-ratio''',
    '2558': '''
        entrance.fraction-decimal-conversion entrance.exponent-laws-m2 entrance.line-through-point
        entrance.parallel-angle-chase radical.simplify entrance.roots-arithmetic entrance.complete-the-square
        radical.simplify entrance.complete-the-square entrance.rationalize-surds entrance.rationalize-surds
        entrance.coordinate-triangle-area entrance.prime-value-factoring entrance.roots-arithmetic
        entrance.reciprocal-power-identity preolympiad.special-products secondary3.exact-linear-system
        entrance.rational-conditions preolympiad.special-products entrance.whole-from-percent
        entrance.integer-fraction-pairs entrance.integer-and-fractional-part preolympiad.special-products
        entrance.count-squares-figure entrance.rationalize-surds preolympiad.which-factor
        entrance.shaded-area-circles entrance.cevian-crossing-ratio entrance.digit-triple-count
        entrance.centroid-area-ratios''',
    '2559': '''
        preolympiad.number-classes entrance.roots-arithmetic linear.word-inequality entrance.star-polygon-angles
        entrance.composite-solid-surface secondary3.two-item-prices entrance.british-flag-theorem
        entrance.symbol-grid-equations entrance.chart-two-series entrance.chart-two-series
        entrance.shaded-area-circles entrance.recast-volume-count entrance.prism-pyramid-volume
        entrance.count-multiples-either secondary3.joint-worker-time entrance.pythagoras-figures
        entrance.solid-net-folding entrance.composite-solid-volume entrance.row-pattern-position
        entrance.average-of-neighbours entrance.clock-hands entrance.flow-splitting entrance.small-integer-system
        entrance.compare-roots-by-powers entrance.best-buy-unit-price entrance.pythagoras-figures
        entrance.logic-deduction entrance.cover-with-circles entrance.round-robin-points
        entrance.congruence-reasoning''',
    '2560': '''
        radical.simplify entrance.roots-arithmetic preolympiad.cylinder-volume entrance.dice-sum-probability
        entrance.roots-arithmetic entrance.counting-arrangements entrance.clock-hands probability.independent-trials
        entrance.inverse-variation secondary3.exact-linear-system probability.random-route
        entrance.recast-volume-count entrance.fraction-change-system entrance.pythagoras-figures
        entrance.similar-right-triangles-parallel entrance.logic-deduction entrance.meeting-speed-system
        entrance.route-count-bridges entrance.composite-solid-volume entrance.inverse-variation
        probability.independent-trials entrance.composite-solid-volume entrance.weight-relations
        entrance.pouring-shares entrance.painted-cube-faces entrance.figure-pattern-count
        entrance.moving-stairs-speed entrance.board-move-count entrance.inverse-variation
        secondary3.quadratic-number-relations''',
    '2561': '''
        entrance.similar-right-triangles-parallel preolympiad.special-products entrance.trapezoid-midline
        radical.simplify entrance.hollow-cylinder entrance.rational-conditions entrance.coordinate-region-area
        entrance.map-colouring entrance.difference-of-squares-count entrance.shaded-area-circles
        entrance.parabola-parameters entrance.data-conditions-statistics entrance.similar-right-triangles-parallel
        entrance.mean-median-mode-conditions entrance.small-integer-system radical.simplify
        entrance.count-triangles-figure entrance.moving-points-distance entrance.cone-from-sector
        entrance.similar-triangles-ratio quad.discriminant entrance.recast-volume-count
        entrance.constrained-extremum entrance.compare-radicals-infinite-nest entrance.integer-statements
        entrance.incircle-right-triangle stats.transform-sums entrance.centroid-area-ratios
        entrance.square-rectangle-area entrance.always-positive-quadratic''',
    '2562 All Star': '''
        entrance.roots-arithmetic entrance.paper-folding entrance.exponent-laws-compare
        entrance.tilted-cylinder-half entrance.quadratic-substitution-equation entrance.chord-angle-chase
        entrance.similar-triangles-ratio entrance.constrained-extremum entrance.dilution
        entrance.integer-bounds-inequalities entrance.cost-profit-ratio entrance.sphere-in-cylinder-ratio
        entrance.rate-over-time preolympiad.special-products secondary3.root-relations entrance.table-reading
        secondary3.quadratic-geometric-dimension entrance.linear-cost-model entrance.divisor-count-formula
        entrance.map-colouring entrance.paper-folding entrance.parabola-from-vertex-point
        entrance.composite-squares-area entrance.similar-right-triangles-parallel entrance.inverse-variation
        probability.draw-together entrance.factor-product-extremes entrance.trapezoid-midline
        entrance.ceiling-division-units entrance.stacked-blocks-volume''',
    '2562': '''
        entrance.pyramid-lateral-area entrance.sphere-in-cylinder-ratio quad.discriminant
        entrance.perpendicular-lines-intercepts entrance.transformations-coordinates entrance.recast-volume-count
        preolympiad.line-intercepts entrance.parabola-parameters entrance.mean-median-mode-conditions
        secondary3.root-relations secondary3.sphere-surface entrance.water-level-graph
        entrance.composite-solid-volume entrance.tank-volume-fraction entrance.quadratic-profit-max
        entrance.cone-from-sector entrance.pythagoras-figures entrance.similar-right-triangles-parallel
        entrance.parallel-angle-chase entrance.geometric-sum-closed-form entrance.similar-right-triangles-parallel
        entrance.constrained-extremum entrance.factor-product-extremes entrance.centroid-area-ratios
        entrance.mirror-reflection-unfolding quad.discriminant entrance.sum-of-squares-zero
        entrance.line-through-point quad.discriminant entrance.factor-quadratic-conditions''',
    '2563': '''
        secondary3.quadratic-geometric-dimension preolympiad.special-products entrance.line-through-point
        secondary3.exact-linear-system entrance.parabola-from-vertex-point secondary3.quadratic-geometric-dimension
        entrance.chart-two-series entrance.pythagoras-figures entrance.rotation-point-triangle
        entrance.mean-adjust-total entrance.rotation-point-triangle entrance.factor-theorem-conditions
        entrance.chart-two-series entrance.stem-leaf-median entrance.ceiling-division-units
        entrance.markup-then-discount entrance.congruence-reasoning radical.simplify
        entrance.integer-and-fractional-part entrance.similar-right-triangles-parallel entrance.parabola-parameters
        entrance.quadratic-profit-max entrance.consecutive-product-plus-one entrance.integer-fraction-pairs
        entrance.triangle-area-ratio entrance.triangle-angle-sum entrance.paper-folding entrance.mean-adjust-total
        entrance.integer-and-fractional-part entrance.integer-statements''',
    '2564': '''
        entrance.parallel-angle-chase entrance.mean-total-parts entrance.chart-two-series secondary3.root-relations
        entrance.quadrilateral-properties secondary3.solve-factor-quadratic entrance.stem-leaf-median
        entrance.mean-adjust-total entrance.parabola-from-vertex-point preolympiad.grouping
        entrance.factor-quadratic-conditions secondary3.numberline-ray entrance.congruence-reasoning
        entrance.congruence-reasoning entrance.gcd-spacing entrance.weight-relations entrance.weighted-average
        entrance.painted-cube-faces entrance.round-robin-points entrance.successive-percent-increase
        entrance.transformations-coordinates entrance.geometric-sum-closed-form entrance.triangle-area-ratio
        entrance.painted-cube-faces entrance.polygon-diagonals-angle-sum entrance.equilateral-triangle-area
        entrance.mean-adjust-total entrance.centroid-area-ratios entrance.cryptarithm-digits
        entrance.rotation-point-triangle''',
    '2565': '''
        entrance.factor-theorem-conditions preolympiad.special-products preolympiad.special-products
        secondary3.quadratic-number-relations entrance.parabola-parameters entrance.composite-solid-volume
        entrance.rolling-cone-turns entrance.recast-volume-count quad.discriminant secondary3.exact-linear-system
        entrance.similar-right-triangles-parallel entrance.number-triple-conditions entrance.polynomial-operations
        quad.discriminant secondary3.quadratic-geometric-dimension entrance.pythagoras-figures
        entrance.trapezoid-midline entrance.similar-right-triangles-parallel entrance.transformations-coordinates
        secondary3.joint-worker-time entrance.grid-path-count entrance.parabola-from-vertex-point
        entrance.stem-leaf-median entrance.tank-volume-fraction entrance.roots-arithmetic
        entrance.integer-statements entrance.square-circle-radius entrance.transformations-coordinates
        entrance.triangle-angle-sum entrance.steps-of-one-or-two''',
    '2566': '''
        entrance.program-flow-steps entrance.complete-the-square entrance.integer-bounds-inequalities
        entrance.whole-from-percent entrance.factor-theorem-conditions entrance.stem-leaf-median
        entrance.integer-and-fractional-part radical.simplify entrance.parabola-from-vertex-point
        entrance.data-conditions-statistics entrance.rationalize-surds entrance.roots-arithmetic
        entrance.chart-two-series entrance.angle-bisector-ratio entrance.rational-expression-monomial
        probability.ordered-pairs secondary3.quadratic-number-relations entrance.rotation-point-triangle
        entrance.similar-triangles-ratio entrance.similar-right-triangles-parallel entrance.polynomial-operations
        entrance.weighted-average preolympiad.special-products entrance.constrained-extremum
        entrance.quadratic-profit-max entrance.cylinder-net-path entrance.transformations-coordinates
        entrance.parabola-from-vertex-point entrance.composite-solid-surface entrance.similar-triangles-ratio''',
    '2567': '''
        primary6.sector-amount entrance.exponent-laws-compare entrance.similar-right-triangles-parallel
        entrance.solve-linear-equation entrance.polynomial-operations quad.discriminant
        secondary3.quadratic-number-relations entrance.stem-leaf-median entrance.parabola-parameters
        entrance.parabola-parameters radical.simplify entrance.exponent-laws-compare entrance.chart-two-series
        entrance.factor-quadratic-conditions entrance.factor-product-extremes entrance.scoring-equation
        entrance.similar-triangles-ratio entrance.trapezoid-midline entrance.quadratic-substitution-equation
        entrance.composite-solid-volume entrance.integer-and-fractional-part entrance.pipe-fill-rates
        entrance.composite-solid-surface entrance.mean-median-mode-conditions entrance.rolling-circle-path
        entrance.shaded-area-circles entrance.box-scaling entrance.similar-right-triangles-parallel
        entrance.lattice-points-lengths entrance.mirror-reflection-unfolding''',
    '2568': '''
        entrance.weight-relations entrance.line-through-point entrance.parallel-tasks-time
        entrance.repeating-decimal-fraction entrance.solid-net-folding entrance.water-level-graph
        entrance.table-reading entrance.arithmetic-pattern-term entrance.pythagoras-figures
        entrance.congruence-reasoning primary4.train-timetable entrance.integer-and-fractional-part
        entrance.composite-squares-area entrance.pyramid-plane-sections entrance.dilution
        entrance.fraction-change-system entrance.meeting-speed-system entrance.mirror-reflection-unfolding
        entrance.mean-median-mode-conditions entrance.triangle-area-ratio entrance.similar-right-triangles-parallel
        entrance.figure-pattern-count entrance.logic-deduction entrance.constrained-extremum
        entrance.cone-from-sector entrance.triangle-area-ratio entrance.pythagoras-figures
        entrance.lattice-points-lengths entrance.triangle-area-ratio entrance.data-conditions-statistics''',
    '2569': '''
        entrance.box-plot-compare entrance.roots-arithmetic entrance.congruence-reasoning
        entrance.polynomial-operations abs.inequality entrance.stem-leaf-median
        entrance.consecutive-product-plus-one function.piecewise entrance.parabola-from-vertex-point
        entrance.quadrilateral-properties secondary3.quadratic-number-relations entrance.integer-bounds-inequalities
        entrance.constrained-extremum entrance.similar-right-triangles-parallel entrance.parabola-from-vertex-point
        entrance.chart-two-series entrance.mean-median-mode-conditions entrance.shaded-area-circles
        entrance.integer-bounds-inequalities entrance.congruence-reasoning entrance.hollow-cylinder
        entrance.data-conditions-statistics entrance.savings-schedule entrance.similar-triangles-ratio
        entrance.parabola-from-vertex-point entrance.transformations-coordinates entrance.triangle-inequality
        entrance.weighted-average entrance.triangle-area-ratio entrance.parabola-line-tangency''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ม.3 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
