"""Write ``sheet.json`` for the เพชรยอดมงกุฎ ม.ปลาย mathematics sheets (re-runnable).

Solvers: ``otk/sheets/phetyod<bank number>_math/qNN.py``. The rest of each record comes from the bank digest, the solver's
docstring (title) and the unit that claims the item's tag (topic). The printed keys were compared after solving.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_phetyod_m6_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-6'
# bank number -> (year, PDF page of the key)
PAPERS = {9960: ('พ.ศ. 2547', 11), 10175: ('พ.ศ. 2548', 17), 10180: ('พ.ศ. 2549', 16), 9592: ('พ.ศ. 2550', 14)}
# items where the printed key does not follow from the question
KEY_WRONG = {
    (9960, 6): 'เฉลยพิมพ์ 3 ซึ่งเป็นเพียงค่าหนึ่งในสองค่าที่ไม่อยู่ในเรนจ์ (3 และ 6)',
    (9960, 33): 'เฉลยพิมพ์ 7 ซึ่งเป็นค่าของ −AB; โจทย์ถาม −2AB = 14',
    (9960, 37): 'เฉลยพิมพ์ 23 แต่ f = x⁴ + 3x³ ให้ h′(−2) = −4',
    (9960, 45): 'เฉลยพิมพ์ 319 แต่ผลต่างก้าวละ 7 จำนวน 47 ก้าวได้ 329; ตัวเลขทางขวาที่พิมพ์ (488, 495, …) ก็ขัดกับลำดับ 3, 10, 17, …',
    (9960, 57): 'เฉลยพิมพ์ 1 แต่ลิมิตที่ −4 เท่ากับ 1/2 และที่ 2 เท่ากับ 1 ผลบวกจึงเป็น 1.5',
    (10175, 10): 'เฉลยพิมพ์ 11 ซึ่งต้องให้ OA = 16a; จาก OA = 5a ที่พิมพ์ได้ 8 + 9.6 = 17.6',
    (10175, 20): 'เฉลยเว้นว่างไว้ คำตอบ 95.61 มาจากตัวแก้',
    (10175, 21): 'เฉลยพิมพ์ 576 แต่ 900 = 30² หาร 648,000 ลงตัวและเป็นพหุคูณของ 12 จึงมีคนกล่าวถูก 3 คนเช่นกัน',
    (10175, 25): 'เฉลยพิมพ์ 12 แต่ f(x) = −2(x − 3)² + 6 ให้ −20/3',
    (10175, 35): 'เฉลยพิมพ์ 11 และ 5 แต่ 5 ได้จาก b = −1 ซึ่งขัดกับ b > 0',
    (10175, 40): 'เฉลยพิมพ์ √5 ซึ่งเป็นระยะของ (a, b); โจทย์ถาม (a², b²) = (1, 4)',
    (10175, 48): 'เฉลยพิมพ์ (1, 2) แต่ x = 2 อยู่ในทั้ง A และ B',
    (10175, 55): 'เฉลยพิมพ์ −40 ซึ่งขาดพจน์ Σa³ = 784 และ f″ = −280',
    (10180, 24): 'เฉลยพิมพ์ 2/3 ซึ่งแบ่งพื้นที่ 11 เป็น 5 กับ 6; แบ่งครึ่งจริงได้ 7/9',
    (10180, 27): 'เฉลยพิมพ์ 24 ซึ่งเป็นผลคูณพจน์แรกเพียงพจน์เดียว; รวมสามพจน์ได้ 984',
    (10180, 32): 'เฉลยพิมพ์ −13/2 ซึ่งได้จาก OB = 3p − 2q; โจทย์พิมพ์ 3p + 2q จึงได้ 7/2',
    (10180, 41): 'เฉลยพิมพ์ a/(1 + 1,000a) แต่ผลบวกของจำนวนคี่ 100 ตัวแรกคือ 10,000',
    (10180, 45): 'เฉลยพิมพ์ [−1, 1] แต่ที่ x = 1 อนุกรมไดเวอร์เจนต์',
    (10180, 59): 'เฉลยพิมพ์ 2√2 (ด้านขนานแกน) แต่จัตุรัส |x| + |y| ≤ 2√2 อยู่ภายในเส้นโค้งและมีด้านยาว 4',
    (9592, 22): 'เฉลยพิมพ์ข้อ 2 (20) แต่สมการที่พิมพ์ให้ 8 ซึ่งไม่มีในตัวเลือก',
}
EXTRA = {
    (9960, 3): 'm และ n มีได้หลายคู่ คำตอบมาจากคู่ที่เล็กที่สุด',
    (9960, 14): 'พิมพ์ −2 ไว้ในวงเล็บของ f ซึ่งทำให้ไม่มีลิมิต; คำตอบใช้ f(g(x² + x)) − 2',
    (9960, 44): 'ข้อเดียวกับข้อ 29',
    (10175, 30): 'มีสองคำตอบ และเฉลยรับทั้งสองค่า',
    (10175, 41): 'พจน์ผสมสลับที่กับระบบที่รู้จักกันทั่วไป แต่ค่า A เท่าเดิม',
    (10175, 45): 'เงื่อนไข x ≥ 1 ทำให้ f(x) < 1 จึงไม่มีค่าที่ถาม; 3.73 ได้เมื่อไม่ใช้เงื่อนไขนี้ (x < −1)',
    (10180, 19): 'ข้อเดียวกับข้อ 41 ของปี 2547',
    (10180, 48): 'พิมพ์ 2^(x + 1) ในเซต B; ใช้ 2^(2x + 1) ตามเฉลย',
    (9592, 3): 'x = −2 ทำให้ตัวส่วนชั้นในเป็น 0 คำตอบเป็นค่าในความหมายของลิมิต',
}


def build(number):
    year, key_page = PAPERS[number]
    sheet_id = f'phetyod{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'{number}-*.pdf')
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    topics, items = base.topics_by_tag(), []
    for it in digest['items']:
        n = it['number']
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        extra = f'; {EXTRA[number, n]}' if (number, n) in EXTRA else ''
        source = KEY_WRONG.get((number, n)) or f'เฉลยท้ายเอกสาร (PDF หน้า {key_page}) ตรงกับตัวแก้'
        items.append({
            'number': n,
            'solver': f'q{n:02d}',
            'title': base.title_of(pkg / f'q{n:02d}.py', n),
            'source': it['stem'] + ('\n' + choices if choices else ''),
            'page': it['pages'][0] if it.get('pages') else 0,
            'figure': 'อ่านค่าจากรูปหรือตาราง; ดู docstring ของตัวแก้' if it.get('figure') else '',
            'figure_asset': '',
            'topic': topics[it['tag']],
            'answer': str(importlib.import_module(f'otk.sheets.{sheet_id}.q{n:02d}').ANSWER),
            'generator': '',
            'note': source + extra,
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': f'การแข่งขันคณิตศาสตร์เพชรยอดมงกุฎ ม.ปลาย ({year})',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.6',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
