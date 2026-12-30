"""Knowledge claims for the O-NET mathematics papers of ป.6 (re-runnable, idempotent).

``mathematics/level/primary-6/*-O-NET-.6-*.pdf``, claimed by their exam tag ``O-NET คณิตศาสตร์ ป.6 (month year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_onet_p6.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {
    'entrance-primary-shapes': [
        {
            'id': 'math.entrance.staircase-perimeter',
            'kind': 'concept',
            'title': 'ความยาวรอบรูปของรูปที่ตัดมุมเป็นขั้นบันได',
            'statement': 'เมื่อตัดมุมของรูปสี่เหลี่ยมผืนผ้าเป็นขั้นบันไดที่ทุกมุมเป็นมุมฉาก ความยาวรอบรูปไม่เปลี่ยน เพราะขั้นในแนวนอนรวมกันเท่ากับด้านที่หายไป และขั้นในแนวตั้งก็เช่นกัน',
            'steps': [
                'เลื่อนขั้นในแนวนอนและแนวตั้งออกไปที่ขอบของรูปสี่เหลี่ยมผืนผ้า',
                'หาความยาวรอบรูปจาก 2 × (กว้าง + ยาว)',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.overlap-outline',
            'kind': 'concept',
            'title': 'ความยาวรอบรูปของรูปที่วางซ้อนกันหรือชิดกัน',
            'statement': 'ความยาวรอบรูปรวมเท่ากับผลบวกของความยาวรอบรูปแต่ละรูป ลบด้วยสองเท่าของด้านที่ใช้ร่วมกัน และลบด้วยความยาวรอบรูปของส่วนที่ซ้อนกัน',
            'steps': [
                'หาความยาวรอบรูปของแต่ละรูปแล้วรวมกัน',
                'ลบสองเท่าของด้านที่ชิดกัน และลบความยาวรอบรูปของส่วนที่ซ้อนทับ',
            ],
            'sources': [],
            'covered_by': [],
        },
        {
            'id': 'math.entrance.mirror-completed-figure',
            'kind': 'procedure',
            'title': 'ต่อรูปให้สมมาตรรอบแกน แล้วหาความยาวรอบรูปหรือพื้นที่',
            'statement': 'ส่วนที่สะท้อนเท่ากันทุกประการกับรูปเดิม พื้นที่จึงเป็นสองเท่า แต่ความยาวรอบรูปต้องตัดส่วนที่อยู่บนแกนสมมาตรออกก่อนคูณสอง',
            'steps': [
                'หาแกนสมมาตรและสะท้อนทุกจุดไปยังอีกข้างในระยะที่เท่ากัน',
                'นับความยาวรอบรูปของครึ่งรูปโดยไม่นับส่วนที่อยู่บนแกน แล้วคูณสอง',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-primary-volume': [
        {
            'id': 'math.entrance.box-scaling',
            'kind': 'concept',
            'title': 'ขยายทุกมิติของทรงสี่เหลี่ยมมุมฉาก k เท่า ปริมาตรเป็น k³ เท่า',
            'statement': 'ถ้าความกว้าง ความยาว และความสูงเป็น k เท่าของเดิม ปริมาตรเป็น k × k × k เท่าของเดิม และพื้นที่ผิวเป็น k × k เท่า',
            'steps': [
                'เขียนปริมาตรใหม่เป็น (k × กว้าง) × (k × ยาว) × (k × สูง)',
                'คูณปริมาตรเดิมด้วย k³',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-primary-ratio': [
        {
            'id': 'math.entrance.shortest-route-network',
            'kind': 'procedure',
            'title': 'เส้นทางสั้นที่สุดในแผนผัง',
            'statement': 'ระยะทางของเส้นทางคือผลบวกของระยะทางแต่ละช่วง เส้นทางที่มีจำนวนช่วงมากกว่าอาจสั้นกว่าได้',
            'steps': [
                'แจกแจงเส้นทางที่เป็นไปได้ผ่านจุดที่กำหนด',
                'รวมระยะทางทุกช่วงของแต่ละเส้นทางแล้วเปรียบเทียบ',
                'ใช้มาตราส่วนเปลี่ยนเป็นระยะทางจริงในขั้นสุดท้าย',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-primary-whole-numbers': [
        {
            'id': 'math.entrance.primes-in-range',
            'kind': 'procedure',
            'title': 'หาจำนวนเฉพาะในช่วงที่กำหนด',
            'statement': 'จำนวนเฉพาะคือจำนวนนับที่มากกว่า 1 และมีตัวหารเพียง 1 กับตัวมันเอง คำว่า ระหว่าง ไม่รวมจำนวนที่เป็นปลายช่วง',
            'steps': [
                'เขียนจำนวนในช่วงโดยไม่รวมปลายช่วง',
                'ตัดจำนวนที่หารด้วย 2, 3, 5, … ลงตัว โดยลองตัวหารเฉพาะที่กำลังสองไม่เกินจำนวนนั้น',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
}

# month and year of the exam -> unit(s) of the items in order, without ``math.``
OWN = {
    'ก.พ. 2559': '''
        entrance.shaded-percent-grid primary4.rounding-statement entrance.compare-decimal-times entrance.gcd-spacing
        entrance.decimal-money-word entrance.multi-step-money entrance.square-sector-shaded
        entrance.mirror-completed-figure primary5.fraction-decimal-to-percent entrance.solid-net-folding
        entrance.quadrilateral-properties entrance.decimal-money-word primary6.sector-amount
        entrance.event-certainty entrance.shortest-route-network entrance.linear-distribution-equation
        entrance.figure-pattern-count entrance.lcm-meeting-time primary6.discounted-price primary5.box-volume''',
    'ก.พ. 2560': '''
        entrance.decimal-place-value entrance.map-directions entrance.parallel-angle-chase
        entrance.tank-volume-fraction entrance.solve-linear-equation primary6.rectangle-minus-triangle
        primary6.circumference-distance entrance.event-certainty primary6.area-from-base-height
        entrance.compare-discounts entrance.table-reading entrance.primes-in-range
        primary5.decimal-round-final-expression entrance.table-reading primary4.decimal-order entrance.prism-net
        primary5.percent-of-amount entrance.figure-pattern-count entrance.gcd-spacing
        entrance.ceiling-division-units''',
    'ก.พ. 2561': '''
        entrance.fraction-order-of-operations primary4.compare-order-fractions entrance.fraction-decimal-conversion
        primary4.rounding-statement primary3.denomination-total entrance.gcd-lcm-statements primary5.letter-cycle
        entrance.weight-relations entrance.parallel-angle-chase entrance.triangle-angle-sum
        primary6.right-triangle-area entrance.arc-perimeter entrance.prism-net entrance.chart-two-series
        entrance.event-certainty entrance.whole-from-percent entrance.rate-over-time
        entrance.fraction-order-of-operations primary5.repeated-box-volume primary6.sector-amount''',
    'ก.พ. 2562': '''
        entrance.fraction-decimal-conversion entrance.fraction-order-of-operations entrance.gcd-lcm-statements
        primary4.rounding-statement primary6.discounted-price primary6.decimal-bag-count
        entrance.shortest-route-network primary5.box-volume entrance.clock-elapsed-time
        entrance.wire-shapes-perimeter entrance.prism-net entrance.quadrilateral-properties
        entrance.parallel-angle-chase entrance.arithmetic-pattern-term entrance.event-certainty
        primary5.line-graph-read entrance.solve-linear-equation entrance.multi-step-money
        primary5.missing-box-dimension entrance.chart-two-series''',
    'ก.พ. 2563': '''
        entrance.compare-decimal-times primary4.rounding-statement entrance.fraction-order-of-operations
        entrance.gcd-lcm-statements primary5.profit-loss-price entrance.compare-fraction-expressions
        entrance.clock-elapsed-time entrance.ceiling-division-units entrance.map-scale-ratio entrance.arc-perimeter
        entrance.quadrilateral-properties entrance.solid-net-folding entrance.quadrilateral-properties
        entrance.arithmetic-pattern-term entrance.event-certainty entrance.chart-two-series
        entrance.solve-linear-equation primary6.right-triangle-area entrance.tank-volume-fraction
        primary6.sector-amount''',
    'มี.ค. 2564': '''
        entrance.multi-step-money entrance.order-of-operations-nested entrance.fraction-order-of-operations
        primary4.compare-order-fractions entrance.decimal-expression entrance.weight-relations
        entrance.figure-pattern-count primary6.equivalent-ratio primary5.original-from-discount
        entrance.clock-elapsed-time entrance.solid-net-folding entrance.quadrilateral-properties
        entrance.composite-solid-volume entrance.composite-squares-area primary6.semicircle-area
        primary5.line-graph-read entrance.ceiling-division-units entrance.fraction-of-remainder
        primary6.sector-amount entrance.map-scale-ratio''',
    'ก.พ. 2565': '''
        entrance.order-of-operations-nested entrance.decimal-expression primary4.compare-order-fractions
        entrance.cost-profit-ratio entrance.arithmetic-pattern-term entrance.clock-elapsed-time
        primary5.length-equivalence-statement primary6.decimal-bag-count entrance.box-scaling
        entrance.overlap-outline primary5.line-graph-read entrance.ratio-chain-parts primary6.profit-loss-percent
        entrance.wire-shapes-perimeter primary6.sector-difference''',
    'ก.พ. 2566': '''
        entrance.order-of-operations-nested entrance.multi-step-money primary4.compare-order-fractions
        entrance.whole-from-percent entrance.arithmetic-pattern-term entrance.clock-elapsed-time
        entrance.ceiling-division-units entrance.staircase-perimeter entrance.shaded-area-circles
        entrance.quadrilateral-properties primary5.line-graph-read primary6.decimal-bag-count
        entrance.ratio-chain-parts entrance.tank-volume-fraction primary6.missing-sector''',
    'ก.พ. 2567': '''
        entrance.order-of-operations-nested entrance.multi-step-money primary4.compare-order-fractions
        entrance.whole-from-percent entrance.arithmetic-pattern-term entrance.clock-elapsed-time
        entrance.ceiling-division-units entrance.staircase-perimeter entrance.shaded-area-circles
        entrance.quadrilateral-properties primary5.line-graph-read primary6.decimal-bag-count
        entrance.ratio-chain-parts entrance.tank-volume-fraction primary6.missing-sector''',
    'ก.พ. 2568': '''
        primary5.direct-proportion entrance.decimal-expression primary4.compare-order-fractions
        primary6.equivalent-ratio entrance.arithmetic-pattern-term entrance.clock-elapsed-time
        primary5.length-equivalence-statement entrance.composite-solid-volume entrance.arc-perimeter
        entrance.quadrilateral-properties primary6.sector-difference entrance.multi-step-money
        primary6.profit-loss-percent primary6.radius-from-circumference primary5.line-graph-read''',
    'ม.ค. 2569': '''
        entrance.order-of-operations-nested entrance.multi-step-money primary4.compare-order-fractions
        entrance.ratio-chain-parts entrance.arithmetic-pattern-term primary4.mixed-unit-duration-statement
        entrance.capacity-units-word primary5.box-volume primary6.right-triangle-area
        entrance.quadrilateral-properties primary5.line-graph-read entrance.decimal-money-word primary6.resale-chain
        entrance.decimal-expression primary6.sector-difference''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'O-NET คณิตศาสตร์ ป.6 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
