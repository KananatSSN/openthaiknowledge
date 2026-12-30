"""Knowledge claims for the TEDET mathematics papers of ป.2 (re-runnable, idempotent).

``mathematics/level/secondary-*/*-TEDET*.pdf``, claimed by their exam tag ``TEDET คณิตศาสตร์ ป.2 (year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p2.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {
    'entrance-primary-shapes': [
        {
            'id': 'math.entrance.flip-figures',
            'kind': 'concept',
            'title': 'การพลิกรูป',
            'statement': 'เมื่อพลิกรูปข้ามเส้นตรง ด้านที่อยู่สองข้างของเส้นจะสลับกัน ส่วนแนวที่ขนานกับเส้นคงเดิม และการพลิกแต่ละครั้งทำให้เห็นอีกด้านหนึ่งของกระดาษ',
            'steps': [
                'ดูว่าเส้นที่ใช้พลิกเป็นแนวตั้งหรือแนวนอน',
                'พลิกข้ามแนวตั้งให้สลับซ้ายกับขวา พลิกข้ามแนวนอนให้สลับบนกับล่าง',
                'ตรวจตำแหน่งของมุมหรือจุดเด่นของรูปกับตัวเลือก',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.shape-names-sides',
            'kind': 'concept',
            'title': 'การจำแนกรูปด้วยจำนวนด้าน',
            'statement': 'รูปหลายเหลี่ยมเรียกชื่อตามจำนวนด้าน ซึ่งเท่ากับจำนวนมุม ส่วนรูปที่มีเส้นโค้งไม่เป็นรูปหลายเหลี่ยม',
            'steps': [
                'แยกรูปที่มีเส้นโค้งออก',
                'นับด้านหรือมุมของแต่ละรูป',
                'รวมจำนวนรูปที่มีจำนวนด้านเท่ากัน',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-primary-word-problems': [
        {
            'id': 'math.entrance.unit-length-counting',
            'kind': 'concept',
            'title': 'การวัดความยาวด้วยการนับหน่วย',
            'statement': 'ความยาวเท่ากับจำนวนหน่วยที่วางต่อกันจากปลายหนึ่งถึงอีกปลายหนึ่ง และเมื่อวัดสิ่งเดียวกัน หน่วยที่ยาวกว่าจะใช้จำนวนน้อยกว่า',
            'steps': [
                'หาจุดเริ่มต้นและจุดสิ้นสุดของสิ่งที่วัด',
                'นับจำนวนหน่วยระหว่างสองจุด โดยไม่นับส่วนที่ซ้อนกันซ้ำ',
                'เปรียบเทียบหรือคูณด้วยความยาวของหนึ่งหน่วย',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.capacity-compare',
            'kind': 'concept',
            'title': 'การเปรียบเทียบความจุและปริมาณน้ำ',
            'statement': 'ภาชนะที่กว้างเท่ากันมีน้ำมากกว่าเมื่อระดับน้ำสูงกว่า และเมื่อตวงน้ำปริมาณเดียวกัน ภาชนะที่ใหญ่กว่าจะตวงน้อยครั้งกว่า',
            'steps': [
                'ดูว่าสิ่งใดเท่ากัน เช่น ความกว้าง ระดับน้ำ หรือปริมาณน้ำทั้งหมด',
                'เปรียบเทียบทีละคู่จากสิ่งที่ต่างกัน',
                'เรียงลำดับจากผลการเปรียบเทียบ',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.scale-reading',
            'kind': 'concept',
            'title': 'การอ่านค่าจากเครื่องชั่ง',
            'statement': 'ค่าที่เข็มชี้เท่ากับค่าของขีดใหญ่ก่อนหน้ารวมกับจำนวนช่องเล็กคูณค่าของหนึ่งช่อง และเครื่องชั่งแสดงน้ำหนักของทุกสิ่งที่วางอยู่ด้านบน',
            'steps': [
                'หาค่าของหนึ่งช่องเล็กจากระยะระหว่างขีดใหญ่',
                'อ่านค่าที่เข็มชี้',
                'ลบค่าที่อ่านได้สองครั้งเพื่อหาน้ำหนักของสิ่งที่เพิ่มขึ้น',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
}

# year of the test -> unit(s) of the items in order, without ``math.``
OWN = {
    '2557': '''
        entrance.arithmetic-pattern-term entrance.unit-length-counting entrance.arithmetic-pattern-term
        entrance.mixed-operations entrance.large-add-sub entrance.flip-figures entrance.clock-elapsed-time
        entrance.mixed-operations entrance.large-add-sub entrance.solve-linear-equation
        entrance.arithmetic-pattern-term entrance.solve-linear-equation entrance.compare-large-numbers
        entrance.unit-length-counting entrance.mixed-operations entrance.solve-linear-equation
        entrance.tile-shape-enumeration entrance.mixed-operations entrance.solve-linear-equation
        entrance.row-pattern-position entrance.round-robin-points entrance.paper-folding
        entrance.number-triple-conditions entrance.count-triangles-figure entrance.units-digit-power
        entrance.solve-linear-equation entrance.magic-square entrance.inequality-bounds entrance.ratio-chain-parts
        entrance.defined-operation''',
    '2558': '''
        entrance.arithmetic-pattern-term entrance.compare-large-numbers entrance.compare-large-numbers
        entrance.shape-names-sides entrance.row-pattern-position entrance.mixed-operations
        entrance.clock-elapsed-time entrance.shape-names-sides entrance.mixed-operations entrance.flip-figures
        entrance.place-value-digit-values entrance.solve-linear-equation entrance.table-reading
        entrance.mixed-operations entrance.inequality-bounds entrance.digit-condition-casework
        entrance.distinct-digit-numbers entrance.mixed-operations entrance.small-integer-system
        entrance.mixed-operations entrance.magic-square entrance.inequality-bounds entrance.distinct-digit-numbers
        entrance.distinct-digit-numbers entrance.symbol-grid-equations entrance.figure-pattern-count
        entrance.arithmetic-pattern-term entrance.count-triangles-figure entrance.pouring-shares
        entrance.counting-arrangements''',
    '2559': '''
        entrance.arithmetic-pattern-term entrance.compare-large-numbers entrance.inequality-bounds
        entrance.large-add-sub entrance.board-move-count entrance.figure-pattern-count entrance.large-add-sub
        entrance.row-pattern-position entrance.board-move-count entrance.map-directions entrance.taxicab-distance
        entrance.count-squares-figure entrance.overlap-outline entrance.quadrilateral-properties
        entrance.sign-grid-count entrance.order-of-operations-nested entrance.shape-names-sides
        entrance.compare-large-numbers entrance.flip-figures entrance.table-reading entrance.capacity-compare
        entrance.unit-length-counting entrance.paper-folding entrance.logic-deduction
        entrance.ceiling-division-units entrance.tile-shape-enumeration entrance.magic-square entrance.table-reading
        entrance.connect-all-places entrance.mirrored-clock-time''',
    '2560': '''
        entrance.place-value-digit-values entrance.capacity-compare entrance.shape-names-sides
        entrance.unit-length-counting entrance.scale-reading entrance.order-of-operations-nested
        entrance.defined-operation entrance.map-directions entrance.tile-shape-enumeration entrance.calendar-weekday
        entrance.mixed-operations entrance.digit-condition-casework entrance.inequality-bounds
        entrance.arithmetic-pattern-term entrance.stacked-blocks-volume entrance.chart-two-series
        entrance.legs-count-equation entrance.row-pattern-position entrance.overlap-outline
        entrance.mirror-completed-figure entrance.fraction-of-remainder entrance.paper-folding
        entrance.shortest-route-network entrance.scale-reading entrance.weight-relations entrance.paper-folding
        entrance.round-robin-points entrance.figure-pattern-count entrance.legs-count-equation
        entrance.logic-deduction''',
    '2561': '''
        entrance.solid-lines-planes entrance.order-of-operations-nested entrance.queue-position-count
        entrance.shape-names-sides entrance.arithmetic-table-entry entrance.count-squares-figure
        entrance.weight-relations entrance.mixed-operations entrance.stacked-blocks-volume
        entrance.small-integer-system entrance.figure-pattern-count entrance.magic-square entrance.table-reading
        entrance.unit-length-counting entrance.row-pattern-position entrance.flip-figures entrance.latin-square-fill
        entrance.paper-folding entrance.calendar-weekday entrance.lcm-meeting-time entrance.legs-count-equation
        entrance.age-ratio-system entrance.capacity-compare entrance.ratio-chain-parts
        entrance.number-triple-conditions entrance.arithmetic-table-entry entrance.board-move-count
        entrance.scale-reading entrance.arithmetic-table-entry entrance.powers-evaluate''',
    '2562 All Star': '''
        entrance.distinct-digit-numbers entrance.ratio-chain-parts entrance.place-value-digit-values
        entrance.units-digit-power entrance.solve-linear-equation entrance.unit-length-counting
        entrance.mixed-operations entrance.unit-length-counting entrance.arithmetic-pattern-term
        entrance.stacked-blocks-volume entrance.digit-condition-casework entrance.cryptarithm-digits
        entrance.range-count-multiples entrance.digit-condition-casework entrance.arithmetic-table-entry
        entrance.small-integer-system entrance.workers-length-days entrance.decode-from-examples
        entrance.count-squares-figure entrance.figure-pattern-count entrance.digit-condition-casework
        entrance.digit-position-sequence entrance.counting-arrangements entrance.counting-arrangements
        entrance.age-ratio-system entrance.round-robin-points entrance.clock-elapsed-time
        entrance.count-triangles-figure entrance.lcm-meeting-time entrance.route-count-bridges''',
    '2562': '''
        entrance.scale-reading entrance.mixed-operations entrance.defined-operation entrance.capacity-compare
        entrance.shape-names-sides entrance.stacked-blocks-volume entrance.figure-pattern-count
        entrance.solve-linear-equation entrance.large-add-sub entrance.unit-length-counting
        entrance.place-value-digit-values entrance.ratio-chain-parts entrance.arithmetic-pattern-term
        entrance.decode-from-examples entrance.row-pattern-position entrance.table-reading
        entrance.queue-position-count entrance.distinct-digit-numbers entrance.symbol-grid-equations
        entrance.calendar-weekday entrance.coin-change-count entrance.small-integer-system entrance.weight-relations
        entrance.digit-condition-casework entrance.calendar-weekday entrance.tile-shape-enumeration
        entrance.unit-length-counting entrance.counting-arrangements entrance.number-triple-conditions
        entrance.coin-count-system''',
    '2563': '''
        entrance.solve-linear-equation entrance.large-add-sub entrance.arithmetic-pattern-term
        entrance.symbol-grid-equations entrance.mixed-operations entrance.solve-linear-equation
        entrance.large-add-sub entrance.table-reading entrance.count-squares-figure entrance.arithmetic-pattern-term
        entrance.inequality-bounds entrance.calendar-weekday entrance.legs-count-equation entrance.logic-deduction
        entrance.range-count-multiples entrance.digit-condition-casework entrance.counting-arrangements
        entrance.pictograph-reading entrance.counting-arrangements entrance.mixed-operations
        entrance.logic-deduction entrance.cryptarithm-digits entrance.venn-region-counts entrance.inequality-bounds
        entrance.digit-condition-casework entrance.weight-relations entrance.number-triple-conditions
        entrance.pictograph-reading entrance.coin-change-count entrance.figure-pattern-count''',
    '2564': '''
        entrance.shape-names-sides entrance.shape-names-sides entrance.shape-names-sides entrance.shape-names-sides
        entrance.mixed-operations entrance.small-integer-system entrance.unit-length-counting
        entrance.solve-linear-equation entrance.unit-length-counting entrance.large-add-sub entrance.scale-reading
        entrance.pictograph-reading entrance.mixed-operations entrance.arithmetic-pattern-term
        entrance.legs-count-equation entrance.unit-length-counting entrance.program-flow-steps
        entrance.logic-deduction entrance.digit-condition-casework entrance.digit-condition-casework
        entrance.mean-total-parts entrance.scoring-equation entrance.row-pattern-position entrance.ratio-chain-parts
        entrance.table-reading entrance.coin-change-count entrance.distinct-digit-numbers
        entrance.cryptarithm-digits entrance.digit-position-sequence entrance.periodic-schedule-total''',
    '2565': '''
        entrance.shape-names-sides entrance.capacity-compare entrance.mixed-operations entrance.map-directions
        entrance.row-pattern-position entrance.shape-names-sides entrance.cryptarithm-digits
        entrance.mixed-operations entrance.decode-from-examples entrance.pictograph-reading entrance.paper-folding
        entrance.arithmetic-pattern-term entrance.large-add-sub entrance.scale-reading entrance.calendar-weekday
        entrance.digit-condition-casework entrance.symbol-grid-equations entrance.count-squares-figure
        entrance.table-reading entrance.table-reading entrance.overlap-outline entrance.figure-pattern-count
        entrance.defined-operation entrance.symbol-grid-equations entrance.count-squares-figure
        entrance.compare-large-numbers entrance.small-integer-system entrance.pictograph-reading
        entrance.digit-position-sequence entrance.coin-change-count''',
    '2566': '''
        entrance.row-pattern-position entrance.mixed-operations entrance.arithmetic-table-entry
        entrance.shape-names-sides entrance.shape-names-sides entrance.shape-names-sides entrance.mixed-operations
        entrance.mixed-operations entrance.logic-deduction entrance.pictograph-reading entrance.overlap-outline
        entrance.unit-length-counting entrance.logic-deduction entrance.unit-length-counting entrance.table-reading
        entrance.pictograph-reading entrance.mixed-operations entrance.scale-reading entrance.table-reading
        entrance.table-reading entrance.digit-condition-casework entrance.digit-condition-casework
        entrance.figure-pattern-count entrance.row-pattern-position entrance.coin-change-count
        entrance.wire-shapes-perimeter entrance.counting-arrangements entrance.defined-operation
        entrance.legs-count-equation entrance.decode-from-examples''',
    '2567': '''
        entrance.shape-names-sides entrance.number-triple-conditions entrance.arithmetic-table-entry
        entrance.mixed-operations entrance.overlap-outline entrance.mixed-operations entrance.mixed-operations
        entrance.large-add-sub entrance.table-reading entrance.tile-shape-enumeration entrance.scale-reading
        entrance.stacked-blocks-volume entrance.unit-length-counting entrance.decode-from-examples
        entrance.tile-shape-enumeration entrance.row-pattern-position entrance.map-directions
        entrance.compare-large-numbers entrance.pictograph-reading entrance.ceiling-division-units
        entrance.row-pattern-position entrance.small-integer-system entrance.round-robin-points
        entrance.number-triple-conditions entrance.decode-from-examples entrance.table-reading
        entrance.distinct-digit-numbers entrance.unit-length-counting entrance.legs-count-equation
        entrance.coin-count-system''',
    '2568': '''
        entrance.large-add-sub entrance.taxicab-distance entrance.mixed-operations entrance.mixed-operations
        entrance.capacity-compare entrance.mixed-operations entrance.ceiling-division-units
        entrance.venn-region-counts entrance.count-triangles-figure entrance.table-reading
        entrance.square-rectangle-area entrance.compare-large-numbers entrance.pictograph-reading
        entrance.pictograph-reading entrance.queue-position-count entrance.inequality-bounds
        entrance.venn-region-counts entrance.tile-shape-enumeration entrance.weight-relations
        entrance.symbol-grid-equations entrance.row-pattern-position entrance.table-reading
        entrance.board-move-count entrance.capacity-compare entrance.solve-linear-equation
        entrance.coin-change-count entrance.row-pattern-position entrance.counting-arrangements
        entrance.scoring-equation entrance.decode-from-examples''',
    '2569': '''
        entrance.large-add-sub entrance.solve-linear-equation entrance.arithmetic-table-entry
        entrance.row-pattern-position entrance.table-reading entrance.scale-reading entrance.capacity-compare
        entrance.square-rectangle-area entrance.unit-length-counting entrance.stacked-blocks-volume
        entrance.row-pattern-position entrance.pouring-shares entrance.digit-condition-casework
        entrance.arithmetic-pattern-term entrance.inequality-bounds entrance.pictograph-reading
        entrance.ceiling-division-units entrance.stacked-blocks-volume entrance.number-triple-conditions
        entrance.ceiling-division-units entrance.logic-deduction entrance.unit-length-counting
        entrance.logic-deduction entrance.pictograph-reading entrance.figure-pattern-count
        entrance.symbol-grid-equations entrance.venn-region-counts entrance.count-squares-figure
        entrance.counting-arrangements entrance.unit-length-counting''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ป.2 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
