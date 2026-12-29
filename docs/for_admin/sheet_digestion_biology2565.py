"""Idempotently write the POSN 2565 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2565.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-65-biology.pdf"
SHA256 = "4fe25ed0db1cd934"
SHEET = "posn2565_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (1, "four-duties-of-the-cell-surface", "หน้าที่ของเยื่อหุ้มเซลล์", "โครงสร้างของเซลล์",
        "Which of five listed jobs belong to the cell membrane.", "",
        "เยื่อหุ้มเซลล์แสดงขอบเขตของเซลล์ ควบคุมสารเข้าออก รับสัญญาณ และเชื่อมกับเซลล์ข้างเคียง ส่วนการแบ่งห้องภายในเซลล์เป็นหน้าที่ของเยื่อหุ้มออร์แกเนลล์",
        ("ดูว่าสารผ่านหรือไม่", "หาตัวรับหรือช่อง", "นับจำนวนเยื่อหุ้ม"),
        "Item d is also a job of the membrane, but no option lists a, c, d and e together."),
    2: (1, "molecules-that-build-the-cell-surface", "โมเลกุลในเยื่อหุ้มเซลล์", "โครงสร้างของเซลล์",
        "Which membrane molecule receives signals from outside.", "",
        "ไกลโคโปรตีนเป็นโปรตีนที่มีสายน้ำตาล หลายชนิดเป็นตัวรับสัญญาณ ฟอสโฟลิพิดเรียงเป็นสองชั้น คอเลสเทอรอลแทรกระหว่างหาง และโปรตีนช่องให้ไอออนผ่าน",
        ("หาชั้นไขมัน", "หาโปรตีน", "ดูว่ามีสายน้ำตาลหรือช่อง"),
        "Schematic; molecules are not to scale."),
    3: (1, "why-yeast-makes-ethanol", "การหมักแอลกอฮอล์ของยีสต์", "การหายใจระดับเซลล์",
        "Why yeast cells turn pyruvate into alcohol.", "",
        "เมื่อไม่มีออกซิเจน ยีสต์เปลี่ยนไพรูเวตเป็นเอทานอล เพื่อเปลี่ยน NADH กลับเป็น NAD⁺ ให้ไกลโคลิซิสดำเนินต่อได้",
        ("หาไกลโคลิซิส", "หาจุดที่เสียคาร์บอนไดออกไซด์", "ตาม NADH กลับเป็น NAD⁺"),
        "Recast on one original map."),
    4: (1, "muscle-molecules-with-and-without-oxygen", "สารในกล้ามเนื้อเมื่อมีและขาดออกซิเจน", "การหายใจระดับเซลล์",
        "Which molecules appear in muscle respiration with and without enough oxygen.", "",
        "กลูโคสและ NADH พบทั้งเมื่อมีและขาดออกซิเจน คาร์บอนไดออกไซด์เกิดเมื่อมีออกซิเจน กรดแลกติกสะสมเมื่อขาดออกซิเจน กล้ามเนื้อไม่สร้างเอทานอล",
        ("แยกสองสภาวะ", "ดูว่าเกิดในไกลโคลิซิสหรือไม่", "ดูผลของการหมักในกล้ามเนื้อ"),
        "A resting muscle makes a little lactate as well; the plate shows what builds up."),
    5: (1, "how-cytosol-nadh-reaches-the-mitochondrion", "การผ่านเยื่อหุ้มไมโทคอนเดรีย", "การหายใจระดับเซลล์",
        "What a cell does with cytosol NADH that cannot enter the matrix.", "",
        "NADH ในไซโทซอลผ่านเยื่อหุ้มชั้นในของไมโทคอนเดรียไม่ได้ จึงส่งอิเล็กตรอนให้สารตัวกลางนำเข้าไปแทน",
        ("หาด้านในของไมโทคอนเดรีย", "ดูสิ่งที่ผ่านเยื่อหุ้ม", "แยกโมเลกุลจากอิเล็กตรอน"),
        "The shuttle is drawn as one carrier; real shuttles use several proteins."),
    6: (1, "acetyl-coa-from-fat-and-sugar", "acetyl CoA จากไขมันและน้ำตาล", "การหายใจระดับเซลล์",
        "Why fat gives more energy than the same weight of carbohydrate.", "",
        "กรดไขมันถูกตัดทีละ 2 คาร์บอนเป็น acetyl CoA จึงได้มากกว่ากลูโคส ซึ่งให้เพียง 2 โมเลกุล",
        ("นับคาร์บอน", "แยกน้ำตาลจากกรดไขมัน", "หารด้วย 2"),
        "Fat is also more reduced than sugar, which adds to its energy."),
    7: (2, "colchicine-stops-the-spindle", "ผลของ colchicine ต่อการแบ่งเซลล์", "การแบ่งเซลล์",
        "Two like cells started mitosis together, one in colchicine; which statement is right.", "A cell with chromosomes lined up on a spindle, and a cell with scattered chromosomes and no spindle.",
        "colchicine ยับยั้งการสร้างเส้นใยสปินเดิล โครมาทิดจึงไม่ถูกแยก แต่ละโครโมโซมยังมี 2 โครมาทิด และเซลล์ไม่แบ่งไซโทพลาซึม",
        ("หาเส้นใยสปินเดิล", "นับโครมาทิดต่อโครโมโซม", "นับเซลล์"),
        "Option ง follows the cell while the drug is present."),
    8: (2, "telling-the-big-molecules-apart", "ประเภทของสารชีวโมเลกุล", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which class of biomolecule a drawn helix belongs to.", "A single coiled chain with repeating carbon and nitrogen, side groups marked R and dotted hydrogen bonds.",
        "เกลียวแอลฟาเป็นสายพอลิเพปไทด์สายเดียวที่ขดและยึดด้วยพันธะไฮโดรเจน ส่วนกรดนิวคลีอิกเป็นเกลียวคู่ที่มีคู่เบสอยู่ตรงกลาง",
        ("นับจำนวนสาย", "ดูหน่วยย่อย", "ดูพันธะระหว่างสาย"),
        "The plate is a new drawing, not a copy of the paper's helix."),
    9: (2, "the-sugar-chain-a-banana-peel-lacks", "แหล่งที่พบพอลิแซ็กคาไรด์", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which carbohydrate is not found in a banana peel.", "",
        "เปลือกกล้วยมีเพกทิน เซลลูโลส และแป้ง แต่ไม่มีไคทิน ซึ่งพบในโครงร่างภายนอกของสัตว์ขาปล้องและผนังเซลล์ของฟังไจ",
        ("ระบุแหล่ง", "แยกพืชกับสัตว์", "จับคู่กับชนิดของสาร"),
        "Recast on four original drawings."),
    10: (2, "who-supplies-the-membranes-pumps", "การลำเลียงสารผ่านเยื่อหุ้มเซลล์", "การลำเลียงสารผ่านเซลล์",
        "Which statement about transport across the cell membrane is right.", "",
        "กอลจิบอดีส่งโปรตีนลำเลียงไปยังเยื่อหุ้มเซลล์ วิตามินดีละลายในไขมันจึงแพร่ผ่านได้ น้ำผ่านโปรตีนช่องได้เร็ว และ facilitated diffusion ไม่ใช้พลังงาน",
        ("ระบุสาร", "ดูทางผ่าน", "ดูว่าใช้พลังงานหรือไม่"),
        "Option ค is reached by ruling out the other three; the Golgi body supplies the pumps but does not itself do active transport."),
    11: (2, "black-in-males-yellow-in-females", "ลักษณะที่เพศมีผลต่อการแสดงออก", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "How body colour of a fly is inherited, from two reciprocal crosses with counts.", "",
        "ถ้าผลของการผสมสลับพ่อแม่เหมือนกัน แต่อัตราส่วนในสองเพศกลับกัน (3:1 กับ 1:3) ยีนอยู่บนออโตโซม และเพศมีอิทธิพลต่อการแสดงออก",
        ("แยกตามเพศ", "หาอัตราส่วน", "เทียบสองเพศ"),
        "The question continues on page 3."),
    12: (3, "testcross-ratio-of-linked-genes", "การผสมทดสอบกับยีนที่อยู่บนโครโมโซมเดียวกัน", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Which cross and ratio shows two genes on the same chromosome.", "",
        "การผสมทดสอบของยีนที่แยกอิสระให้ลูก 1:1:1:1 ถ้ายีนอยู่บนโครโมโซมเดียวกัน ลูกแบบเดิมจะมากกว่าแบบที่เกิดจากครอสซิงโอเวอร์ เช่น 4:1:1:4",
        ("หาแท่งที่สูง", "จับคู่แอลลีลเดิม", "ดูลูกแบบใหม่"),
        "The ratio in ข does not come from any simple cross of two double heterozygotes."),
    13: (3, "dominant-short-legs-on-the-x", "ยีนเด่นบนโครโมโซม X ของแมลงหวี่", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Which conclusion fits two reciprocal crosses of short-legged and long-legged flies.", "A table of parents and first-generation counts for two crosses.",
        "พ่อที่มีแอลลีลเด่นบน X ให้ลูกสาวแสดงลักษณะทั้งหมด แต่ลูกชายไม่แสดง ผลต่างกันเมื่อสลับพ่อแม่จึงชี้ว่ายีนอยู่บนโครโมโซม X",
        ("หาแอลลีลของแม่", "หาแอลลีลบน X ของพ่อ", "แยกลูกตามเพศ"),
        "The 3:1 in ง counts both sexes together: all daughters and half the sons."),
    14: (3, "feathers-only-cocks-can-show", "ลักษณะที่แสดงออกเฉพาะเพศ", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "What the offspring of two heterozygous short-feathered chickens say about long feathers.", "",
        "ลักษณะที่แสดงเฉพาะเพศ (sex-limited) พบในเพศเดียวเท่านั้น แม้อีกเพศมีจีโนไทป์เดียวกัน ส่วน sex-influenced พบได้ทั้งสองเพศ แต่เฮเทอโรไซโกตแสดงต่างกัน",
        ("หาจีโนไทป์เดียวกัน", "เทียบสองเพศ", "ดู Hh และ hh"),
        "Option ง is not tested by the counts alone, but a gene on a sex chromosome would not give 12:4 and 16:0."),
    15: (3, "from-food-test-to-enzyme", "การทดสอบสารอาหาร", "สารอินทรีย์ในสิ่งมีชีวิต",
        "What is true of a food that turns iodine blue but fails the biuret and paper tests.", "",
        "อาหารที่ทำให้ไอโอดีนเป็นสีน้ำเงินคือแป้ง ซึ่งย่อยด้วยอะไมเลสจากน้ำลายและตับอ่อน",
        ("อ่านสีไอโอดีน", "อ่านสีไบยูเร็ต", "ดูรอยบนกระดาษ"),
        "Colours are model colours."),
    16: (4, "where-cane-sugar-is-split", "แหล่งของเอนไซม์ย่อยอาหาร", "ระบบย่อยอาหาร",
        "What happens to the sugar when fresh cane juice is drunk.", "",
        "ซูโครสในน้ำอ้อยถูกย่อยเป็นกลูโคสและฟรักโทส ด้วยเอนไซม์ซูเครสที่ผนังลำไส้เล็ก ปากและตับอ่อนมีเอนไซม์ย่อยแป้ง",
        ("ระบุอวัยวะ", "ดูสารตั้งต้น", "ดูหน่วยที่ได้"),
        "The pancreas also sends enzymes for protein and fat; only starch is drawn."),
    17: (4, "digestion-is-hydrolysis", "ปฏิกิริยาในการย่อยอาหาร", "ระบบย่อยอาหาร",
        "Which statement about chemical digestion is right.", "",
        "การย่อยอาหารทางเคมีเป็นไฮโดรลิซิส คือใช้น้ำสลายพันธะ เอนไซม์ช่วยลดพลังงานกระตุ้นของปฏิกิริยา",
        ("หาโมเลกุลน้ำ", "ดูทิศของลูกศร", "ดูพันธะก่อนและหลัง"),
        "Combustion is also a redox reaction; the last case asks for the picture that shows the electrons."),
    18: (4, "acid-in-the-brain-fluid-speeds-breathing", "การควบคุมการหายใจ", "ระบบหายใจ",
        "What raises the breathing rate during exercise.", "",
        "CO₂ ที่เพิ่มขึ้นทำให้น้ำเลี้ยงสมองและไขสันหลังเป็นกรดมากขึ้น ตัวรับที่เมดัลลาออบลองกาตาจึงกระตุ้นให้หายใจเร็วขึ้น",
        ("หาก้านสมอง", "แยกพอนส์กับเมดัลลา", "หาตัวรับที่หลอดเลือดแดง"),
        "The artery sensors sit in the carotid arteries and the aorta, not the pulmonary artery of options ค and ง."),
    19: (4, "platelets-before-fibrin", "ลำดับการห้ามเลือด", "ระบบหมุนเวียนเลือด",
        "Which step of clotting comes first after a wound.", "",
        "เมื่อหลอดเลือดฉีกขาด หลอดเลือดหดตัว เกล็ดเลือดมาเกาะและถูกกระตุ้น จากนั้นโพรทรอมบินเป็นทรอมบิน ซึ่งเปลี่ยนไฟบริโนเจนเป็นไฟบริน",
        ("ดูความกว้างของหลอดเลือด", "หาเกล็ดเลือด", "หาเส้นใย"),
        "In the body the steps overlap."),
    20: (4, "heart-and-vessels-after-blood-loss", "การตอบสนองเมื่อเสียเลือด", "ระบบหมุนเวียนเลือด",
        "How the body answers a loss of blood.", "",
        "เมื่อเสียเลือด ความดันเลือดลดลง ประสาทซิมพาเทติกจึงกระตุ้นหัวใจให้เต้นเร็วขึ้น และทำให้หลอดเลือดหดตัว",
        ("นับคลื่นหัวใจ", "ดูรูหลอดเลือด", "จับคู่กับสถานการณ์"),
        "Traces are drawn for one equal length of time."),
    21: (4, "what-makes-immunity-adaptive", "ภูมิคุ้มกันแบบจำเพาะและไม่จำเพาะ", "ระบบภูมิคุ้มกัน",
        "Which statement about adaptive immunity is right.", "",
        "ภูมิคุ้มกันแบบจำเพาะมีลิมโฟไซต์ที่มีตัวรับหลากหลาย แต่ละเซลล์จำเพาะต่อแอนติเจนหนึ่งแบบ ใช้เวลาหลายวันในครั้งแรก และมีเซลล์ความจำ",
        ("ดูว่าจำเพาะหรือไม่", "ดูตัวรับ", "ดูการตอบสนองครั้งที่สอง"),
        "Recast on four original drawings."),
    22: (5, "unbroken-dark-makes-short-day-plants-flower", "ช่วงมืดวิกฤตกับการออกดอก", "การตอบสนองของพืช",
        "What a chart of four light treatments says about when a plant flowers.", "Four 24-hour bars: 8 h light and 16 h dark flowers; 16 h light and 8 h dark, a long night broken by light, and a long day broken by dark do not.",
        "พืชวันสั้นออกดอกเมื่อช่วงมืดต่อเนื่องยาวถึงค่าวิกฤต แสงที่คั่นกลางคืนทำให้ไม่ออกดอก แต่ความมืดที่คั่นกลางวันไม่มีผล",
        ("หาช่วงมืดแต่ละช่วง", "เลือกช่วงที่ยาวที่สุด", "เทียบกับค่าวิกฤต"),
        "The paper's plant has a critical night of 16 h; ours has 12 h and new treatments."),
    23: (5, "roots-that-follow-water-over-gravity", "การตอบสนองของพืชต่อสิ่งเร้า", "การตอบสนองของพืช",
        "Which statement about plant responses to light, gravity, water and touch is right.", "",
        "เมื่อขาดน้ำ อะไมโลพลาสต์ที่ปลายรากลดลง รากจึงตอบสนองต่อแรงโน้มถ่วงน้อยลง และเจริญเข้าหาความชื้นได้ดีขึ้น",
        ("หาสิ่งเร้า", "ดูทิศที่โค้ง", "ดูอะไมโลพลาสต์หรือออกซิน"),
        "The trigger hairs of a flytrap stand on the inner face of the lobes, not on the rim as option ง says."),
    24: (5, "reading-a-floral-formula", "สูตรดอกและแผนภาพดอก", "การสืบพันธุ์ของพืชดอก",
        "Which floral formula matches the claim made about the plant.", "",
        "พืชใบเลี้ยงเดี่ยวมีส่วนของดอกเป็น 3 หรือเท่าของ 3 ดอกสมบูรณ์เพศมีทั้งเกสรเพศผู้และเพศเมีย ดอกที่ไม่มีเกสรเพศเมียไม่ติดผล",
        ("นับกลีบเลี้ยงและกลีบดอก", "นับเกสรเพศผู้", "ดูเกสรเพศเมีย"),
        "In a real lily the sepals look like petals."),
    25: (6, "heat-switched-cytokinin-keeps-leaves-green", "ไซโทไคนินกับการแก่ของใบ", "การตอบสนองของพืช",
        "What three tables on a heat-switched cytokinin gene show.", "Cytokinin levels at 4 and 24 hours in heated and unheated tissue with and without the gene, and leaf ageing after 12 weeks.",
        "ยีนที่ถูกกระตุ้นด้วยความร้อนทำให้ใบสร้างไซโทไคนินเพิ่มขึ้นมาก ไซโทไคนินชะลอการแก่ของใบ",
        ("ดูว่าได้รับความร้อนหรือไม่", "อ่านแท่งกราฟ", "ดูสีใบหลัง 12 สัปดาห์"),
        "Bar heights are model values. In the paper's 24-hour table the gene without heat is about level with the control, so ค does not hold."),
    26: (6, "heartwood-and-sapwood", "เนื้อเยื่อของลำต้นไม้ยืนต้น", "โครงสร้างของพืช",
        "Which statement about the growth of flowering plants is wrong.", "",
        "แก่นไม้อยู่กลางลำต้น สีเข้ม แข็ง และไม่ลำเลียงน้ำ กระพี้อยู่ด้านนอก สีอ่อน และยังลำเลียงน้ำ เปลือกไม้คือเนื้อเยื่อทั้งหมดที่อยู่นอก vascular cambium",
        ("หาชั้นสีเขียวที่แบ่งตัว", "แยกด้านในกับด้านนอก", "ดูสีของเนื้อไม้"),
        "The cambium is drawn green and thicker than life."),
    27: (7, "fruits-that-ripen-after-picking", "การสุกของผลไม้", "การตอบสนองของพืช",
        "What growth, respiration and ethylene curves say about two groups of fruit.", "Curves for two plant groups; in group A respiration and ethylene surge as the fruit ripens, in B they stay low. A table lists far higher ethylene in group A.",
        "ผลไม้ที่บ่มสุกได้ เช่น กล้วย มะม่วง และทุเรียน มีการหายใจและเอทิลีนเพิ่มสูงขณะสุก ส่วนองุ่นหรือสับปะรดไม่มีช่วงดังกล่าว",
        ("หาจุดสูงสุดของการหายใจ", "อ่านวันที่", "เทียบกับเอทิลีน"),
        "Days are model values."),
    28: (7, "seven-cells-of-the-embryo-sac", "เซลล์ในถุงเอ็มบริโอ", "การสืบพันธุ์ของพืชดอก",
        "Which cell does not arise by mitosis in the ovule of a flowering plant.", "",
        "เมกะสปอร์แบ่งไมโทซิส 3 ครั้ง ได้ถุงเอ็มบริโอที่มี 7 เซลล์ 8 นิวเคลียส ได้แก่ เซลล์ไข่ ซินเนอร์จิด 2 เซลล์กลาง 1 และแอนติโพดัล 3 พืชดอกไม่มีอาร์คีโกเนียม",
        ("หาไมโครไพล์", "หาเซลล์ไข่", "นับนิวเคลียสในเซลล์กลาง"),
        "Archegonia belong to mosses, ferns and most gymnosperms."),
    29: (7, "what-each-part-of-the-ovary-becomes", "การเปลี่ยนแปลงของรังไข่หลังปฏิสนธิ", "การสืบพันธุ์ของพืชดอก",
        "What the ovary wall turns into after fertilisation.", "",
        "ผนังรังไข่เจริญเป็นผนังผล (pericarp) ผนังออวุลเป็นเปลือกเมล็ด เซลล์ไข่เป็นเอ็มบริโอ และเซลล์กลางเป็นเอนโดสเปิร์ม",
        ("หาผนังรังไข่", "หาออวุล", "แยกเซลล์ในถุงเอ็มบริโอ"),
        "The exocarp of option ง is only the outer layer of the pericarp."),
    30: (7, "nerve-cord-under-the-gut", "ตำแหน่งเส้นประสาทขนาดใหญ่ของสัตว์", "ระบบประสาท",
        "Which animal has a large ventral nerve cord.", "",
        "สัตว์ขาปล้องอย่างปูมีเส้นประสาทขนาดใหญ่ด้านท้อง สัตว์มีกระดูกสันหลังมีไขสันหลังด้านหลัง ดาวทะเลมีวงแหวนประสาท",
        ("หาทางเดินอาหาร", "ดูตำแหน่งเส้นประสาท", "จับคู่กับกลุ่มสัตว์"),
        "A real crab's ventral ganglia are fused into one mass; the plate spreads them out."),
    31: (7, "pufferfish-poison-stops-the-spike", "ผลของสารพิษต่อศักยะงาน", "ระบบประสาท",
        "Which phase of the action potential a sodium-channel blocker affects.", "",
        "เทโทรโดท็อกซินปิดกั้นช่องโซเดียม โซเดียมไหลเข้าเซลล์ไม่ได้ จึงไม่เกิด depolarization และไม่เกิดศักยะงาน",
        ("หาลูกศร", "ดูว่ากราฟขึ้นหรือไม่", "ดูความเร็วขณะลง"),
        "Traces are model curves."),
    32: (7, "brain-part-behind-a-lost-balance", "สมองส่วนต่าง ๆ กับอาการ", "ระบบประสาท",
        "Which part of the brain is hurt when a crash victim staggers.", "",
        "เซรีเบลลัมควบคุมการทรงตัวและการประสานงานของกล้ามเนื้อ เซรีบรัมควบคุมความคิด ก้านสมองควบคุมการหายใจและหัวใจ ไฮโพทาลามัสควบคุมอุณหภูมิ",
        ("อ่านอาการ", "นึกถึงหน้าที่", "หาตำแหน่งในภาพ"),
        "For learning only, not for diagnosis."),
    33: (8, "who-runs-the-knee-jerk", "ศูนย์ควบคุมรีเฟล็กซ์", "ระบบประสาท",
        "What controls the knee jerk.", "",
        "การกระตุกเข่าเป็นรีเฟล็กซ์ที่ไขสันหลังควบคุม เซลล์รับความรู้สึกส่งต่อให้เซลล์สั่งการโดยตรง การชักมือมีเซลล์ประสานงานคั่น",
        ("ตามเส้นสีน้ำเงิน", "หาจุดเชื่อมต่อ", "ตามเส้นสีแดง"),
        "The brain still learns of the tap afterwards; that path is left out."),
    34: (8, "one-sympathetic-effect-among-four", "ผลของระบบประสาทอัตโนวัติ", "ระบบประสาท",
        "Which effect comes from the sympathetic nervous system.", "",
        "ซิมพาเทติกกระตุ้นต่อมหมวกไตส่วนในให้หลั่งเอพิเนฟรินและนอร์เอพิเนฟริน ส่วนพาราซิมพาเทติกทำให้รูม่านตาหด หัวใจเต้นช้าลง และถุงน้ำดีบีบตัว",
        ("ระบุอวัยวะ", "ดูการเปลี่ยนแปลง", "ถามว่าเป็นภาวะตื่นตัวหรือพัก"),
        "A hormone from the gut, CCK, also squeezes the gall bladder after a fatty meal."),
    35: (8, "nerves-that-carry-taste", "เส้นทางการรับรส", "อวัยวะรับความรู้สึก",
        "Which statement about the sense of taste is right.", "",
        "ตุ่มรับรสแต่ละตุ่มรับได้หลายรส เส้นประสาทสมองคู่ที่ 7 รับรสจากส่วนหน้าของลิ้น คู่ที่ 9 จากโคนลิ้น ศูนย์รับรสอยู่ในเซรีบรัม",
        ("แบ่งลิ้นเป็นส่วนหน้ากับโคน", "ตามเส้นประสาท", "หาปลายทางในสมอง"),
        "Option ค prints glutamine; the umami taste comes from glutamate."),
    36: (8, "first-loss-after-a-torn-eardrum", "โครงสร้างของหูกับการได้ยิน", "อวัยวะรับความรู้สึก",
        "What is the first effect of a torn eardrum on hearing.", "",
        "เสียงทำให้เยื่อแก้วหูสั่น แล้วส่งต่อไปยังกระดูกหู คอเคลีย และเส้นประสาทคู่ที่ 8 ตามลำดับ ถ้าเยื่อแก้วหูฉีกขาด กระดูกหูจะสั่นน้อยลงก่อน",
        ("หารูหู", "เรียงลำดับเส้นทางเสียง", "หาขั้นถัดจากเยื่อแก้วหู"),
        "Schematic; the middle ear is drawn larger than life."),
    37: (8, "cones-rods-and-the-blind-spot", "เซลล์รูปกรวยและเซลล์รูปแท่งในเรตินา", "อวัยวะรับความรู้สึก",
        "Which statement about the eye is right.", "",
        "โฟเวียมีเฉพาะเซลล์รูปกรวย จุดบอดไม่มีเซลล์รับแสงเพราะเป็นทางออกของเส้นประสาทตา ขอบเรตินามีเซลล์รูปแท่งมาก จึงรับแสงสลัวได้ดี",
        ("แยกรูปร่างเซลล์", "นับเซลล์แต่ละชนิด", "จับคู่กับตำแหน่ง"),
        "Counts are model values; the connecting layers are left out."),
    38: (8, "four-prokaryotes-and-their-marks", "ความหลากหลายของโพรแคริโอต", "อาณาจักรมอเนอรา",
        "Which statement about prokaryotes is right.", "",
        "Clostridium เป็นแบคทีเรียรูปแท่งที่สร้างเอนโดสปอร์ โรคฉี่หนูเกิดจาก Leptospira ไมโคพลาสมาเป็นแบคทีเรียที่ไม่มีผนังเซลล์ อาร์เคียไม่มี peptidoglycan",
        ("ดูรูปร่าง", "หาสปอร์หรือผนังเซลล์", "ดูแหล่งที่อยู่"),
        "The paper prints the genus as Clostidium."),
    39: (8, "slime-moulds-eat-water-moulds-absorb", "ราเมือกและราน้ำ", "อาณาจักรโพรทิสตา",
        "Which statement about fungus-like protists is right.", "",
        "ราเมือกกินแบคทีเรียโดยเอนโดไซโทซิส มีระยะเซลล์เดียวและระยะพลาสโมเดียม ราน้ำเป็นเส้นใย ย่อยสารภายนอกเซลล์แล้วดูดซึม",
        ("ดูว่าเป็นเซลล์เดียวหรือเส้นใย", "ดูวิธีกินอาหาร", "ดูระยะในวัฏจักรชีวิต"),
        "Option ข, water moulds digesting dead animals and absorbing the food, is also true of many water moulds; ง is recorded as the marked answer because it is the defining difference."),
    40: (9, "fungi-on-roots-frogs-and-forest-floors", "การดำรงชีวิตของฟังไจ", "อาณาจักรฟังไจ",
        "Which statement about fungi is right.", "",
        "ไมคอร์ไรซาคือฟังไจที่อยู่ร่วมกับรากพืช เห็ดสร้างเบสิดิโอสปอร์จากการสืบพันธุ์แบบอาศัยเพศ แอสโคสปอร์อยู่ในถุงแอสคัส",
        ("ดูที่อยู่", "หาสปอร์", "ดูว่าสปอร์อยู่บนกระบองหรือในถุง"),
        "Option ข is close to true: chytrids do sicken frogs, but the farmed frogs it names mostly carry the disease without dying of it."),
    41: (9, "ferns-horsetails-cycads-and-fruit", "กลุ่มของพืชมีท่อลำเลียง", "ความหลากหลายของสิ่งมีชีวิต",
        "Which statement about four plants is right.", "",
        "เฟินและหญ้าถอดปล้องเป็นมอนิโลไฟต์ ปรงเป็นพืชเมล็ดเปลือยที่แยกเพศต่างต้น พืชดอกมีเมล็ดในผล พืชมีเมล็ดทุกชนิดสร้างสปอร์สองแบบ",
        ("หาอับสปอร์", "หาโคน", "หาผล"),
        "The plants are drawn to different scales."),
    42: (9, "marks-of-molluscs-worms-and-urchins", "ลักษณะสำคัญของไฟลัมสัตว์", "ความหลากหลายของสิ่งมีชีวิต",
        "Which animal group is matched with its own marks.", "",
        "มอลลัสก์มีเท้าและแมนเทิล หนอนตัวกลมไม่เป็นปล้อง ไนดาเรียนมีเข็มพิษแต่ไม่มีเฟลมเซลล์ เอไคโนเดิร์มมีโครงร่างแข็งภายใน",
        ("ดูรูปร่างลำตัว", "หาอวัยวะเด่น", "เทียบกับไฟลัม"),
        "The animals are drawn to different scales."),
    43: (9, "a-haired-animal-that-lays-eggs", "การวางไข่ของสัตว์มีกระดูกสันหลัง", "ความหลากหลายของสิ่งมีชีวิต",
        "Which claim about four vertebrate groups is false.", "",
        "สัตว์เลี้ยงลูกด้วยนมส่วนใหญ่ออกลูกเป็นตัว แต่ตุ่นปากเป็ดวางไข่ นกและสัตว์เลื้อยคลานวางไข่บนบก สัตว์สะเทินน้ำสะเทินบกวางไข่ในน้ำ",
        ("ดูผิวหนัง", "ระบุกลุ่ม", "ดูที่วางไข่"),
        "The paper's table gives group B, with scales and lungs, external fertilisation; reptiles fertilise inside the body."),
    44: (9, "nitrogen-waste-costs-water-or-energy", "ของเสียไนโตรเจนกับการเสียน้ำ", "ระบบขับถ่าย",
        "Which claim about nitrogen waste is false.", "",
        "ปลากระดูกแข็งขับแอมโมเนีย ใช้พลังงานน้อยแต่ใช้น้ำมาก ยูเรียใช้พลังงานมากกว่า กรดยูริกใช้พลังงานมากที่สุดแต่เสียน้ำน้อยที่สุด",
        ("อ่านชื่อของเสีย", "นับหยดน้ำ", "เทียบพลังงานที่ใช้"),
        "Drops are model values."),
    45: (10, "how-skin-sheds-extra-heat", "ผิวหนังกับการควบคุมอุณหภูมิ", "ระบบประสาท",
        "Which changes follow a rise in body temperature.", "",
        "เมื่อร่างกายร้อน หลอดเลือดที่ผิวหนังขยายตัว และไฮโพทาลามัสกระตุ้นประสาทซิมพาเทติกให้ต่อมเหงื่อหลั่งเหงื่อ เมื่อหนาว หลอดเลือดหดตัว",
        ("ดูความกว้างของหลอดเลือด", "ดูเหงื่อ", "ระบุภาวะ"),
        "Statement 1, a lower metabolic rate, is a slow answer to lasting heat; the paper's options leave 2 and 3 as the pair."),
    46: (10, "salt-and-adh-make-strong-urine", "การทำปัสสาวะให้เข้มข้น", "ระบบขับถ่าย",
        "Which factors control how concentrated urine is.", "",
        "น้ำถูกดูดกลับที่ท่อรวมเมื่อ ADH เปิดช่องน้ำและเนื้อไตชั้นในเค็มกว่า แอลโดสเตอโรนเพิ่มการดูดกลับโซเดียม ซึ่งมีผลต่อน้ำและความเข้มข้นของปัสสาวะ",
        ("หาช่องน้ำ", "ดูจุดเกลือตามความลึก", "ตัดสินว่าน้ำออกได้หรือไม่"),
        "Aldosterone acts mainly on the amount of salt and water kept; a stricter reading of the question would leave it out (ก)."),
    47: (10, "where-the-kidney-takes-sodium-back", "การดูดกลับโซเดียมในหน่วยไต", "ระบบขับถ่าย",
        "Which statements about sodium in the kidney are right.", "",
        "ไตดูดกลับโซเดียมประมาณร้อยละ 99 มากที่สุดที่หลอดไตส่วนต้น รองลงมาคือห่วงเฮนเล ท่อรวมดูดกลับน้อยแต่ปรับได้ตามแอลโดสเตอโรน",
        ("ไล่ตามท่อจากโกลเมอรูลัส", "เทียบความหนาของลูกศร", "ระบุชื่อส่วน"),
        "Shares are rounded textbook values."),
    48: (10, "which-way-copying-runs", "การถอดรหัสในเซลล์ยีสต์", "การสังเคราะห์โปรตีน",
        "What a drawing of transcription in yeast shows.", "",
        "RNA polymerase สร้างอาร์เอ็นเอจาก 5′ ไป 3′ ปลาย 5′ ที่ห้อยออกมาจึงเป็นส่วนที่สร้างก่อน เกิดในนิวเคลียส ใช้แมกนีเซียมแต่ไม่ใช้ไพรเมอร์",
        ("หาปลาย 5′", "หาสายที่จับคู่กับอาร์เอ็นเอ", "ระบุทิศการเคลื่อนที่"),
        "Our own drawing; the paper's figure is not copied."),
    49: (10, "read-three-letters-until-a-stop", "จำนวนกรดอะมิโนจากลำดับเบส", "การสังเคราะห์โปรตีน",
        "What a printed DNA strand codes for.", "",
        "อ่านรหัสทีละ 3 เบสจาก 5′ ไป 3′ เริ่มที่ ATG และหยุดที่ TAA TAG หรือ TGA โดยรหัสหยุดไม่ให้กรดอะมิโน แอนติโคดอนของ AUG คือ 5′ CAU 3′",
        ("แบ่งทีละ 3 เบส", "หารหัสหยุด", "นับรหัสก่อนหยุด"),
        "The paper writes the anticodon with T; tRNA has U."),
    50: (11, "cut-and-join-to-make-new-dna", "เอนไซม์ในพันธุวิศวกรรม", "เทคโนโลยีทางดีเอ็นเอ",
        "Which enzymes make recombinant DNA.", "",
        "ดีเอ็นเอสายผสมสร้างโดยใช้เอนไซม์ตัดจำเพาะตัดดีเอ็นเอสองแหล่งให้มีปลายเข้าคู่กัน แล้วใช้ DNA ligase เชื่อม",
        ("ดูว่าสายขาดหรือต่อ", "หาไพรเมอร์", "ดูว่าสองสายแยกหรือไม่"),
        "Enzymes are drawn as plain shapes."),
}


def _write(path, data, indent=2):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


def _state():
    done = len(ITEMS)
    return (f"{'COMPLETE' if done == TOTAL else 'PARTIAL'} {done}/{TOTAL}: questions {', '.join(map(str, sorted(ITEMS)))} have independent "
            "solvers, generators and knowledge claims" + ("" if done == TOTAL else "; the other questions are pending")
            + ". The file is a scan without a text layer; every question is read from rendered pages.")


def main():
    items, digest = [], []
    for number, (page, slug, title, topic, source, figure, statement, steps, note) in sorted(ITEMS.items()):
        key = f"biology.posn2565_q{number:02d}"
        answer = str(import_module(f"otk.sheets.{SHEET}.q{number:02d}").ANSWER)
        paraphrase = f"Question {number}, p{page}: {source}"
        items.append({
            "number": number, "solver": f"q{number:02d}", "title": title, "source": paraphrase,
            "page": page, "figure": figure, "figure_asset": "", "topic": topic, "answer": answer,
            "generator": key, "note": note})
        digest.append({
            "number": number, "stem": paraphrase, "choices": {}, "tag": "", "pages": [page],
            "figure": bool(figure), "answer": answer, "solution": "", "section": ""})
        _write(ROOT / f"otk/knowledge/biology/{slug}.json", {
            "subject": "ชีวะ", "topic": topic, "level": LEVEL,
            "units": [{
                "id": f"biology.{slug.replace('-', '_')}.procedure", "kind": "procedure",
                "title": title, "statement": statement, "steps": list(steps),
                "sources": [{"sheet": SOURCE, "item": number}], "covered_by": [key],
                "note": note}]})
    _write(ROOT / f"otk/sheets/{SHEET}/sheet.json", {
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2565",
        "source_pdf": f"openthaiknowledge-bank/{SOURCE}", "subject": "ชีวะ", "level": LEVEL,
        "note": _state(), "items": items}, indent=1)
    bank = ROOT / "openthaiknowledge-bank"
    if bank.is_dir():
        _write(bank / "_digest" / Path(SOURCE).with_suffix(".json"), {
            "source": SOURCE, "sha256": SHA256, "layout": "numbered",
            "note": _state() + " Paraphrases only; original wording is not reproduced.",
            "items": digest}, indent=1)
        lines = [f"# {Path(SOURCE).stem}", "",
                 f"Source: `openthaiknowledge-bank/{SOURCE}` · {len(digest)} questions · "
                 "paraphrased from rendered pages", ""]
        for item in digest:
            lines += [f"## {item['number']}", ""]
            if item["figure"]:
                lines += [f"*(figure on p.{item['pages'][0]})*", ""]
            lines += [item["stem"], "", f"**ตอบ** {item['answer']}", ""]
        target = bank / "_digest" / Path(SOURCE).with_suffix(".md")
        target.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
