"""Idempotently write the POSN 2562 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2562.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-62-biology.pdf"
SHA256 = "ddc70e98903b7976"
SHEET = "posn2562_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (1, "follow-a-swallowed-germ", "การย่อยสลายภายในเซลล์สัตว์", "โครงสร้างของเซลล์",
        "Which three structures take part in digestion inside an animal cell.", "",
        "สิ่งที่เซลล์กลืนเข้ามาอยู่ในเอนโดโซม แล้วรวมกับไลโซโซมซึ่งมีเอนไซม์ย่อยสลายที่บรรจุจากกอลจิบอดี",
        ("ตามถุงที่กลืนเข้ามา", "หาถุงที่มีเอนไซม์", "หาแหล่งบรรจุเอนไซม์"),
        "The enzymes are first made on the rough ER, which the plate leaves out."),
    2: (1, "sugars-start-in-one-place-end-in-another", "การเติมน้ำตาลให้โปรตีน", "โครงสร้างของเซลล์",
        "Where adding sugar to a membrane glycoprotein starts and ends.", "",
        "โปรตีนที่สร้างบนเอนโดพลาสมิกเรติคูลัมแบบขรุขระได้รับน้ำตาลชุดแรกที่นั่น แล้วส่งไปกอลจิบอดีเพื่อตัดแต่งและเติมน้ำตาลให้สมบูรณ์ก่อนไปเยื่อหุ้มเซลล์",
        ("หาที่ที่เริ่มมีน้ำตาล", "ตามถุงขนส่ง", "หาที่ที่น้ำตาลครบ"),
        "Some sugars are added only in the Golgi body; the paper means the main route."),
    3: (1, "count-the-loaded-carriers", "สารพลังงานสูงจากการสลายกลูโคส", "การหายใจระดับเซลล์",
        "Which lettered electron carriers come from glycolysis and the Krebs cycle.", "An electron transport chain: A feeds the first pump, B the second complex, C and D are carriers.",
        "กลูโคสหนึ่งโมเลกุลให้ 2 NADH ในไกลโคลิซิส 2 NADH ในขั้นเชื่อม และ 6 NADH กับ 2 FADH2 ในวัฏจักรเครบส์",
        ("นับ NADH", "นับ FADH2", "นับ ATP"),
        "ATP in the Krebs cycle may be made as GTP first."),
    4: (1, "who-takes-the-electrons-last", "ลูกโซ่ถ่ายทอดอิเล็กตรอน", "การหายใจระดับเซลล์",
        "Which claim about a drawn electron transport chain is false.", "The same lettered chain, with ATP made below the membrane.",
        "อิเล็กตรอนจาก NADH ผ่านโปรตีนในเยื่อหุ้มชั้นในไปยังออกซิเจนซึ่งเป็นตัวรับสุดท้าย โปรตอนไหลกลับผ่านเอนไซม์สร้าง ATP ซึ่งให้ ATP ในเมทริกซ์",
        ("เริ่มที่ NADH", "ตามอิเล็กตรอน", "ตามโปรตอน"),
        "Iron in cytochrome c switches between Fe2+ and Fe3+. Complex II is left out."),
    5: (2, "phosphate-handed-straight-to-adp", "การสร้าง ATP ระดับสารตั้งต้น", "การหายใจระดับเซลล์",
        "Which claim about a drawn enzyme step is false.", "An enzyme moves a phosphate from its substrate to ADP.",
        "การสร้าง ATP ระดับสารตั้งต้นคือการย้ายหมู่ฟอสเฟตจากสารตั้งต้นไปยัง ADP โดยตรง พบในไกลโคลิซิสและในเมทริกซ์ของไมโทคอนเดรีย",
        ("ดูว่าอะไรย้าย", "ดูว่าย้ายไปที่ใด", "ตั้งชื่อปฏิกิริยา"),
        "In animals the matrix enzyme often makes GTP rather than ATP."),
    6: (2, "yeast-with-air-and-without", "การหายใจระดับเซลล์ของยีสต์", "การหายใจระดับเซลล์",
        "Which claim about cell respiration in yeast is right.", "",
        "ยีสต์ที่มีออกซิเจนสลายกลูโคสเป็นคาร์บอนไดออกไซด์และน้ำ ได้ ATP มาก เมื่อขาดออกซิเจนจะหมักได้เอทานอล คาร์บอนไดออกไซด์ และ ATP สองโมเลกุล",
        ("ดูสารที่เหลือ", "นับคาร์บอนไดออกไซด์", "นับ ATP"),
        "About 30 ATP is a usual modern estimate; older books give 36 or 38."),
    7: (2, "count-dots-then-count-arms", "จำนวนโครมาทิดในระยะต่าง ๆ", "การแบ่งเซลล์",
        "Which comparison of chromatid counts at different stages is right.", "",
        "จำนวนโครมาทิดเพิ่มเป็นสองเท่าหลังระยะ S และลดลงครึ่งหนึ่งเมื่อจบไมโอซิส I เซลล์ในแอนาเฟส I ยังมีโครมาทิดเท่ากับโพรเฟส",
        ("นับเซนโทรเมียร์", "ดูว่าแต่ละแท่งมีกี่โครมาทิด", "คูณกัน"),
        "Once parted, each chromatid counts as a chromosome; the paper still counts it as one chromatid."),
    8: (2, "straight-coiled-branched-or-with-nitrogen", "พอลิแซ็กคาไรด์สี่ชนิด", "สารชีวโมเลกุล",
        "Which claim about sugars and sugar chains is right.", "",
        "ไคทินเป็นสายของ N-แอซีทิลกลูโคซามีน เซลลูโลสเป็นกลูโคสเชื่อมด้วยพันธะบีตา 1,4 อะไมโลสและไกลโคเจนเป็นกลูโคสเชื่อมด้วยพันธะแอลฟา โดยไกลโคเจนแตกแขนงมาก",
        ("ดูหมู่ข้าง", "ดูว่าตรงหรือขด", "ดูการแตกแขนง"),
        "Real chains hold hundreds to thousands of units."),
    9: (2, "wall-or-no-wall-in-two-liquids", "ออสโมซิสของเซลล์พืชและสัตว์", "การลำเลียงสารผ่านเซลล์",
        "Which claims about red cells and water-weed cells in two beakers hold.", "",
        "ในสารละลายไฮเพอร์โทนิก น้ำออกจากเซลล์ เซลล์สัตว์เหี่ยวและเซลล์พืชเกิดพลาสโมไลซิส ในสารละลายไฮโพโทนิก น้ำเข้าเซลล์ เซลล์สัตว์แตกแต่เซลล์พืชเต่ง ออสโมซิสไม่ใช้พลังงาน",
        ("ดูความเข้มข้นภายนอก", "หาทิศทางของน้ำ", "ดูว่ามีผนังเซลล์หรือไม่"),
        "Red cells are drawn large beside the plant cell."),
    10: (3, "count-tails-then-read-the-head", "ลิพิดสี่ชนิด", "สารชีวโมเลกุล",
        "Which claims about a drawn glycolipid hold.", "The formula of a cerebroside: sphingosine, one fatty acid and one sugar ring.",
        "ไตรเอซิลกลีเซอรอลมีสามหางและไม่มีหัวชอบน้ำ ฟอสโฟลิพิดและไกลโคลิพิดมีสองหางกับหัวชอบน้ำ จึงเป็นแอมฟิพาทิก คอเลสเตอรอลมีวงแหวนสี่วง",
        ("นับหาง", "ดูส่วนหัว", "ตั้งชื่อ"),
        "Sphingosine is itself built from the amino acid serine, so claim 1 is a tempting trap."),
    11: (3, "man-only-but-not-on-y", "พันธุประวัติของสี่ครอบครัว", "ลักษณะที่นอกเหนือกฎของเมนเดล",
        "Which claim explains a disease seen only in the men of a drawn family.", "A family tree of ten people; women 1 and 6 are stated to lack and to carry the allele.",
        "โรคที่พ่อถ่ายทอดให้ลูกชายได้ และผ่านลูกสาวปกติไปยังหลานชายได้ โดยหญิงไม่แสดงอาการ เกิดจากยีนบนออโตโซมที่แสดงออกตามอิทธิพลของฮอร์โมนเพศ",
        ("ตรวจว่าพ่อส่งให้ลูกชายหรือไม่", "ตรวจว่าผ่านลูกสาวหรือไม่", "ดูว่าหญิงมีอาการหรือไม่"),
        "Every way of passing on is tried by listing all genotypes, taking the disease as fully showing."),
    12: (3, "count-the-capital-letters", "ยีนหลายคู่กับความยาวหูกระต่าย", "ลักษณะที่นอกเหนือกฎของเมนเดล",
        "Which claim about rabbit ear length set by five equal genes is false.", "",
        "ลักษณะที่ควบคุมด้วยยีนหลายคู่คำนวณได้จากจำนวนแอลลีลเด่นทั้งหมด พ่อแม่ที่ยาวเท่ากันแต่มีแอลลีลเด่นคนละตำแหน่ง อาจมีลูกที่ยาวกว่าหรือสั้นกว่าทั้งคู่",
        ("หาค่าต่อหนึ่งแอลลีล", "นับแอลลีลเด่น", "คูณแล้วบวกค่าต่ำสุด"),
        "Exactly 20 cm cannot occur with steps of 1.5 cm; 19.5 cm is used to test the paper's claim."),
    13: (4, "only-daughters-carry-the-patches", "โรคที่เกิดจากแอลลีลเด่นบนโครโมโซม X", "ลักษณะที่นอกเหนือกฎของเมนเดล",
        "Which claim about a skin disease seen only in women is right.", "Four backs with dark patches in different places.",
        "แอลลีลเด่นบนโครโมโซม X ที่ทำให้ลูกชายแท้ง จะพบโรคเฉพาะหญิงซึ่งเป็นเฮเทอโรไซกัสทุกคน รอยโรคเป็นหย่อมเพราะแต่ละเซลล์ปิดโครโมโซม X แบบสุ่ม",
        ("ดูโครโมโซมเพศ", "ดูแอลลีล", "ทำนายผล"),
        "The plate shows cells as a schematic mosaic, not real skin."),
    14: (4, "count-the-colour-changes", "ยีนสามตำแหน่งบนโครโมโซมเดียวกัน", "ลักษณะที่นอกเหนือกฎของเมนเดล",
        "Which flower is rarest among the young of a plant with three linked genes.", "Two chromosomes: A, B and C in order on one, a, b and c on the other.",
        "ยีนสามตำแหน่งบนโครโมโซมเดียวกันมักไปด้วยกัน เซลล์สืบพันธุ์ที่สลับเฉพาะยีนตรงกลางต้องเกิดครอสซิงโอเวอร์สองครั้ง จึงพบน้อยที่สุด",
        ("หาแบบเดิม", "นับจุดเปลี่ยน", "เรียงโอกาส"),
        "Each class has a mirror partner, such as aBc, that is just as rare."),
    15: (4, "passage-vat-carpet-or-drain", "หน้าที่ของทางเดินอาหารแต่ละส่วน", "ระบบย่อยอาหาร",
        "Which claim about parts of the gut in people and cows is right.", "",
        "หลอดอาหารของคนเป็นทางผ่าน กระเพาะหมักของวัวเจริญจากหลอดอาหารและมีจุลินทรีย์หมักหญ้า ลำไส้เล็กดูดซึมสารอาหาร ลำไส้ใหญ่ดูดน้ำกลับ",
        ("ดูสิ่งที่อยู่ในท่อ", "ดูผนัง", "บอกหน้าที่"),
        "Many books still count the first three chambers as gullet-derived, as the paper does."),
    16: (5, "sugar-to-blood-fat-to-lymph", "การย่อยและดูดซึมนม", "ระบบย่อยอาหาร",
        "Which claim about drinking plain cow's milk is right.", "",
        "แล็กโทสในนมถูกแล็กเทสที่ผนังลำไส้เล็กย่อยเป็นกลูโคสและกาแล็กโทส แล้วเข้าหลอดเลือดฝอย ส่วนไขมันเข้าหลอดน้ำเหลืองฝอย",
        ("หาเอนไซม์", "ตามน้ำตาล", "ตามไขมัน"),
        "Short fatty acids, common in milk, can go straight to the blood."),
    17: (5, "cut-by-enzyme-or-just-broken-up", "การย่อยสารอาหารชนิดต่าง ๆ", "ระบบย่อยอาหาร",
        "Which claim about digesting different foods is right.", "",
        "แป้งส่วนใหญ่ถูกย่อยเป็นน้ำตาลโมเลกุลเดี่ยวที่ลำไส้เล็ก ไขมันถูกน้ำดีทำให้แตกตัวก่อนที่ไลเพสจากตับอ่อนจะย่อย วัวอาศัยเอนไซม์ของจุลินทรีย์ย่อยเซลลูโลส",
        ("ดูสารอาหาร", "ดูตัวตัด", "ดูแหล่งที่มา"),
        "Choice ค, that enzymes break bonds in food, also reads as true; ข is taken as the intended answer."),
    18: (5, "pull-the-sheet-fill-the-balloons", "แบบจำลองการหายใจ", "ระบบหายใจ",
        "What happens as a person breathes in.", "",
        "เมื่อหายใจเข้า กะบังลมหดตัวและกระดูกซี่โครงยกสูง ปริมาตรทรวงอกเพิ่ม ความดันลด อากาศจึงไหลเข้าปอด",
        ("ดูแผ่นยาง", "คิดปริมาตรและความดัน", "หาทิศของอากาศ"),
        "The jar's glass wall does not move, so it leaves out the ribs."),
    19: (5, "same-again-or-better-the-second-time", "ภูมิคุ้มกันแบบจำเพาะและไม่จำเพาะ", "ระบบภูมิคุ้มกัน",
        "Which of four is a nonspecific defence.", "",
        "ภูมิคุ้มกันแบบไม่จำเพาะ เช่น การอักเสบ ตอบสนองเร็วและเท่าเดิมทุกครั้ง แบบจำเพาะเริ่มช้าในครั้งแรก แต่เซลล์ความจำทำให้ครั้งต่อไปเร็วและแรงกว่า",
        ("ดูเวลาเริ่ม", "เทียบสองครั้ง", "ตัดสินว่ามีความจำหรือไม่"),
        "Curves are schematic and share one scale."),
    20: (5, "four-curves-one-journey", "ความดันและความเร็วเลือดในหลอดเลือด", "ระบบหมุนเวียนเลือด",
        "Which claim fits deep blood vessels at high pressure.", "",
        "หลอดเลือดแดงมีความดันและความเร็วเลือดสูง หลอดเลือดฝอยมีพื้นที่หน้าตัดรวมมากที่สุดและเลือดไหลช้าที่สุด หลอดเลือดดำเก็บเลือดไว้มากที่สุด",
        ("หาจุดสูงสุดและต่ำสุด", "เทียบกับชนิดหลอดเลือด", "ตั้งชื่อปริมาณ"),
        "Points show the trend; each panel has its own scale."),
    21: (5, "small-wave-then-tall-beat", "คลื่นไฟฟ้าหัวใจ", "ระบบหมุนเวียนเลือด",
        "Which claim about how the human heart works is right.", "",
        "ไซโนเอเทรียลโนดกระตุ้นให้หัวใจเต้นเอง คลื่นเล็กคือห้องบนถูกกระตุ้น ยอดสูงคือห้องล่างถูกกระตุ้น ระบบประสาทอัตโนมัติปรับอัตราการเต้น",
        ("นับคลื่นเล็ก", "นับยอดสูง", "เทียบสองจำนวน"),
        "Schematic single-lead traces, not for reading a real patient."),
    22: (5, "where-do-the-petals-join", "ตำแหน่งรังไข่ของดอก", "การสืบพันธุ์ของพืชดอก",
        "Which plant has a flower built like the drawing.", "A flower cut lengthwise with its ovary below the petals.",
        "ดอกทับทิมมีรังไข่ใต้วงกลีบ ดอกมะเขือและพริกมีรังไข่เหนือวงกลีบ ดอกบัวหลวงมีรังไข่หลายอันฝังในฐานรองดอก",
        ("หารังไข่", "หาจุดติดของกลีบ", "เทียบตำแหน่ง"),
        "A real lotus holds more ovaries than the nine drawn; only the arrangement matters."),
    23: (6, "one-tree-or-two", "ดอกแยกเพศและพืชแยกต้น", "การสืบพันธุ์ของพืชดอก",
        "Which claim describes a dioecious plant.", "",
        "พืชแยกต้นมีดอกเพศผู้และดอกเพศเมียอยู่คนละต้น พืชร่วมต้นมีดอกสองเพศแยกดอกในต้นเดียวกัน ดอกสมบูรณ์เพศมีเกสรทั้งสองในดอกเดียว",
        ("ดูเกสรในแต่ละดอก", "ดูดอกทั้งต้น", "เทียบสองต้น"),
        "Choice ค, stamens and pistils in separate flowers, is true of both separate arrangements, so it does not define this one."),
    24: (6, "four-coats-of-a-mango", "ส่วนของผลและเมล็ด", "การสืบพันธุ์ของพืชดอก",
        "Which claim about gametes, fertilising, fruit and seed is false.", "",
        "ผลมะม่วงมีผนังผลสามชั้นจากผนังรังไข่ ชั้นในแข็งหุ้มเมล็ด เปลือกหุ้มเมล็ดเจริญจากผนังออวุล",
        ("เริ่มจากด้านนอก", "นับชั้นของผนังผล", "หาเปลือกหุ้มเมล็ด"),
        "The seed's own coat is drawn thicker than in life."),
    25: (6, "who-packed-the-lunch", "แหล่งอาหารของเอ็มบริโอพืช", "การสืบพันธุ์ของพืชดอก",
        "Which claim about spores, gametophytes and seeds of plants is false.", "",
        "เอ็มบริโอพืชเมล็ดเปลือยใช้อาหารจากแกมีโทไฟต์เพศเมีย (n) ธัญพืชใช้เอนโดสเปิร์ม (3n) ถั่วใช้ใบเลี้ยง (2n) เฟินไม่มีเมล็ด",
        ("นับชุดโครโมโซม", "ดูเปลือกเมล็ด", "บอกแหล่งอาหาร"),
        "Many books loosely call the conifer's store an endosperm; the paper seems to want the strict sense."),
    26: (6, "why-the-leaf-stalk-drops", "การหุบของใบไมยราบ", "การตอบสนองของพืช",
        "Which claim about plant movements is right.", "",
        "พัลไวนัสที่โคนก้านใบไมยราบทำให้ใบหุบเมื่อเซลล์ด้านล่างเสียน้ำอย่างรวดเร็ว ทิศการหุบไม่ขึ้นกับทิศของสิ่งเร้า จึงเป็นนาสติก",
        ("หาโคนก้านใบ", "เทียบเซลล์บนกับล่าง", "อธิบายการตกของก้าน"),
        "Cells are drawn far larger than in life."),
    27: (6, "does-it-point-at-the-signal", "ทรอปิซึมและนาสติก", "การตอบสนองของพืช",
        "Which claim about directed plant movements is right.", "",
        "ทรอปิซึมมีทิศสัมพันธ์กับสิ่งเร้า เช่น รากโค้งตามแรงโน้มถ่วงหรือไปหาน้ำ นาสติกไม่ขึ้นกับทิศของสิ่งเร้า เช่น ดอกทิวลิปบานเมื่ออุ่น",
        ("หาสิ่งเร้า", "ดูทิศการโค้ง", "ตัดสินว่าสัมพันธ์กันหรือไม่"),
        "Tulip petals open because their inner side grows faster in warmth."),
    28: (6, "water-on-the-left-hormone-on-the-right", "ผลของฮอร์โมนพืช", "การตอบสนองของพืช",
        "Which claim about plant hormones is right.", "",
        "ออกซินช่วยให้กิ่งปักชำออกราก จิบเบอเรลลินทำให้ลำต้นยืด ไซโทไคนินชะลอการแก่ของใบ กรดแอบไซซิกยับยั้งการงอกของเมล็ด",
        ("ดูชุดที่ได้น้ำ", "ดูชุดที่ได้ฮอร์โมน", "บอกความต่าง"),
        "The amount matters: too much auxin stops roots growing longer."),
    29: (7, "how-deep-is-the-pore", "ตำแหน่งปากใบกับการคายน้ำ", "การลำเลียงของพืช",
        "Which claim about stomata and water loss is false.", "A leaf slice: a plant with enough water on one side, a dry one on the other, with abscisic acid leaving the xylem.",
        "ปากใบยกสูงคายน้ำได้มาก ปากใบจมและมีขนกักอากาศชื้นไว้จึงคายน้ำน้อย เมื่อเซลล์คุมเสียน้ำ ปากใบจะปิด",
        ("ดูระดับของปากใบ", "ดูขน", "เทียบชั้นอากาศชื้น"),
        "Drops stand for water vapour and are counted only roughly."),
    30: (7, "which-part-is-still-connected", "ก้านสมองกับการหายใจ", "ระบบประสาท",
        "Which brain parts deal with heartbeat and breathing.", "",
        "เมดัลลาสร้างจังหวะหายใจ พอนส์ปรับให้สม่ำเสมอ ไฮโพทาลามัสปรับผ่านระบบประสาทอัตโนมัติ ถ้าตัดใต้เมดัลลาการหายใจจะหยุด",
        ("หารอยตัด", "ดูว่าส่วนใดยังต่ออยู่", "อ่านกราฟ"),
        "The long held breaths of the middle cut also need the vagus nerves cut in the classic experiments."),
    31: (7, "near-the-cord-or-near-the-organ", "เส้นทางประสาทสั่งการ", "ระบบประสาท",
        "Which is not the work of the sympathetic nerves.", "",
        "ซิมพาเทติกมีเซลล์ประสาทตัวแรกสั้น พาราซิมพาเทติกมีตัวแรกยาว โซมาติกมีเซลล์เดียวไปถึงกล้ามเนื้อลาย ซิมพาเทติกกระตุ้นต่อมหมวกไตชั้นในโดยตรง",
        ("นับเซลล์ประสาท", "หาปมประสาท", "ดูอวัยวะปลายทาง"),
        "Sympathetic nerves do reach salivary glands, giving a little thick saliva; the paper means the main flow."),
    32: (7, "wide-or-wrapped-or-both", "ความเร็วของกระแสประสาท", "ระบบประสาท",
        "Which claim about myelin and signal speed is false.", "",
        "กระแสประสาทเร็วขึ้นเมื่อแอกซอนใหญ่ขึ้นและเมื่อมีเยื่อไมอีลิน เพราะศักย์กระโดดจากโนดหนึ่งไปอีกโนดหนึ่ง",
        ("ดูเยื่อไมอีลิน", "ดูความหนา", "เทียบระยะทาง"),
        "Speeds follow the usual rules of thumb: about 6 m/s for each micrometre when wrapped."),
    33: (8, "how-the-gap-is-cleared", "การกำจัดสารสื่อประสาท", "ระบบประสาท",
        "Which claim about messengers between nerve cells is false.", "",
        "สารสื่อประสาทเก็บในถุงของเซลล์ก่อนไซแนปส์ หลังออกฤทธิ์จะถูกเอนไซม์สลาย ถูกดูดกลับ หรือถูกเซลล์เกลียเก็บ ถ้าค้างอยู่จะกระตุ้นต่อเนื่อง",
        ("ดูช่องไซแนปส์", "ตามสารสื่อประสาท", "บอกวิธีกำจัด"),
        "Choices ค and ง are also loose: a messenger mainly acts on the receiver, and it is cleared after it lets go."),
    34: (8, "feel-move-both-or-neither", "รากประสาทไขสันหลัง", "ระบบประสาท",
        "Which claim about the spinal cord is right.", "",
        "รากบนของเส้นประสาทไขสันหลังนำความรู้สึก รากล่างนำคำสั่ง เส้นประสาทไขสันหลังจึงเป็นเส้นประสาทผสม ตัวเซลล์ประสาทอยู่ในเนื้อสีเทา",
        ("หาจุดที่ถูกตัด", "ดูว่าเส้นสีใดขาด", "ทำนายผล"),
        "Two choices of the paper, ก and ค, are both true."),
    35: (8, "follow-the-yellow-stops", "เส้นทางรับความรู้สึกสู่สมอง", "อวัยวะรับความรู้สึก",
        "Which of four has no part in the taste pathway.", "",
        "การรับรสส่งผ่านเส้นประสาทสมองคู่ที่ 7 และ 9 ไปเมดัลลา ทาลามัส และสมองส่วนหน้า การดมกลิ่นไม่ผ่านทาลามัสก่อน",
        ("หาอวัยวะ", "นับจุดแวะ", "หาจุดสิ้นสุด"),
        "Stops are placed roughly; hearing has more stops than drawn."),
    36: (8, "which-cells-take-over-in-the-dark", "เซลล์รูปแท่งและเซลล์รูปกรวย", "อวัยวะรับความรู้สึก",
        "Which claim about human sight is right.", "",
        "เซลล์รูปกรวยแยกสีได้แต่ไวแสงน้อย เซลล์รูปแท่งไวแสงมากแต่แยกสีไม่ได้ ในที่มืดเซลล์รูปแท่งจึงทำงานแทนหลังผ่านไปหลายนาที",
        ("ดูสีของเส้น", "หาจุดเปลี่ยน", "เทียบระดับสุดท้าย"),
        "The brightness scale is schematic; it stands for a logarithmic one."),
    37: (8, "loops-crystals-and-a-snail", "โครงสร้างของหูชั้นใน", "อวัยวะรับความรู้สึก",
        "Which claim about hearing and balance is false.", "",
        "หูชั้นในมีท่อครึ่งวงกลมรับการหมุน ถุงที่มีผลึกรับการเอียง และคอเคลียรับเสียง เซลล์ขนทั้งหมดเป็นตัวรับแรงกล",
        ("หาท่อสามวง", "หาถุงกลาง", "หาท่อรูปก้นหอย"),
        "The three loops stand at right angles in life; the plate flattens them."),
    38: (9, "ring-rods-or-a-coat", "จีโนมของสิ่งมีชีวิตและไวรัส", "อาณาจักรมอเนอรา",
        "Which of four pictures has a genome most like an archaeon's.", "A phage, a bacterium with flagella, a mushroom and a Paramecium.",
        "แบคทีเรียและอาร์เคียมีดีเอ็นเอเป็นวงและไม่มีนิวเคลียส อาร์เคียหลายชนิดมีโปรตีนคล้ายฮิสโตน ยูแคริโอตมีดีเอ็นเอหลายเส้นในนิวเคลียส",
        ("ดูรูปร่างดีเอ็นเอ", "ดูนิวเคลียส", "ดูโปรตีน"),
        "By single genes archaea are nearer to eukaryotes in some ways; the paper asks for the layout of the genome."),
    39: (9, "can-it-grow-without-cells", "ปรสิตภายในเซลล์อย่างแท้จริง", "ความหลากหลายของสิ่งมีชีวิต",
        "Which of four pictures shows a being that must live inside cells.", "A phage, a bacterium with flagella, a mushroom and a Paramecium.",
        "ไวรัสเพิ่มจำนวนได้เฉพาะในเซลล์ที่มีชีวิต ส่วนแบคทีเรียทั่วไปเพิ่มจำนวนได้ในอาหารเพาะเลี้ยงโดยไม่ต้องมีเซลล์อื่น",
        ("ดูขวดซ้าย", "ดูขวดขวา", "เทียบผล"),
        "Germs are drawn large; a virus could not be seen this way."),
    40: (9, "what-is-under-the-cap", "โครงสร้างของเห็ด", "อาณาจักรฟังไจ",
        "Which of four pictures contains chitin.", "A phage, a bacterium with flagella, a mushroom and a Paramecium.",
        "เห็ดประกอบด้วยเส้นใยที่มีผนังไคทิน สร้างสปอร์ที่ครีบใต้หมวก และดูดซึมอาหารด้วยไมซีเลียมใต้ดิน",
        ("ดูส่วนเหนือดิน", "หาที่มาของสปอร์", "ดูส่วนใต้ดิน"),
        "The mushroom drawn has a cap of the red-and-white kind, which is poisonous."),
    41: (9, "which-arrow-halves-the-chromosomes", "วัฏจักรชีวิตแบบสลับ", "ความหลากหลายของสิ่งมีชีวิต",
        "Which row of ticks fits five statements about plants.", "",
        "ในพืช ไมโอซิสให้สปอร์ ส่วนเซลล์สืบพันธุ์เกิดจากแกมีโทไฟต์ซึ่งเป็น n โดยไมโทซิส การปฏิสนธิทำให้กลับเป็น 2n",
        ("หาแถบ 2n และ n", "หาลูกศรที่ข้ามแถบ", "ตั้งชื่อขั้นตอน"),
        "Statement B is loose: mosses to conifers do make gametangia; flowering plants do not."),
    42: (9, "size-and-charge-at-the-sieve", "การกรองที่โกลเมอรูลัส", "ระบบขับถ่าย",
        "Which claims about filtering plasma in the kidney hold.", "",
        "โกลเมอรูลัสกรองตามขนาดและประจุ โมเลกุลเล็กผ่านได้หมด โมเลกุลใหญ่ที่มีประจุลบอย่างแอลบูมินผ่านแทบไม่ได้",
        ("ดูขนาด", "ดูประจุ", "นับอนุภาคที่ผ่าน"),
        "Counts are rounded from classic dextran experiments."),
    43: (9, "hormone-channel-and-salt", "ฮอร์โมนแอนติไดยูเรติกกับท่อรวม", "ระบบขับถ่าย",
        "Which claims about antidiuretic hormone hold.", "",
        "ฮอร์โมนแอนติไดยูเรติกหลั่งจากต่อมใต้สมองส่วนหลัง จับตัวรับที่ท่อรวม ทำให้ช่องน้ำมาอยู่ที่ผิวเซลล์ น้ำจึงไหลไปยังเนื้อไตที่เค็มกว่า",
        ("หาฮอร์โมน", "หาช่องน้ำ", "ดูความเค็มรอบท่อ"),
        "Channels on the blood side, always open, are left out."),
    44: (9, "acid-on-one-pan-base-on-the-other", "สมดุลกรดเบสของเลือด", "ระบบขับถ่าย",
        "What matters most in holding the pH outside cells.", "",
        "ระบบไฮโดรเจนคาร์บอเนตเป็นบัฟเฟอร์หลักของน้ำนอกเซลล์ ปอดปรับ CO2 และไตปรับ HCO3- ค่า pH ขึ้นกับอัตราส่วนของทั้งสอง",
        ("อ่าน pH", "หาค่าที่ผิดปกติ", "บอกว่าต้นเหตุอยู่ที่ปอดหรือไม่"),
        "Each case is shown before the body has made up for it."),
    45: (10, "whose-baby-is-this", "ตัวอ่อนของสัตว์ต่างไฟลัม", "ความหลากหลายของสิ่งมีชีวิต",
        "Which traits and phyla fill a tree of two-sided animals.", "A tree of eight phyla with two traits, A and B, and two phyla, C and D, left out.",
        "มอลลัสก์และแอนเนลิดมีตัวอ่อนโทรโคฟอร์ อาร์โทรพอดและนีมาโทดลอกคราบ เอไคโนเดิร์มและคอร์เดตเป็นดิวเทอโรสโตม",
        ("ดูขนหรือขา", "บอกชื่อตัวอ่อน", "โยงกับไฟลัม"),
        "Not every mollusc or ringed worm still passes through a free trochophore."),
    46: (10, "slime-scales-feathers-or-hair", "ผิวหนังของสัตว์มีกระดูกสันหลัง", "ความหลากหลายของสิ่งมีชีวิต",
        "Which claim about animals is false.", "",
        "สัตว์สะเทินน้ำสะเทินบกมีผิวเปียกและต่อมเมือก สัตว์เลื้อยคลานมีเกล็ดเคราทิน นกมีขนนก สัตว์เลี้ยงลูกด้วยน้ำนมมีเส้นขนและต่อมเหงื่อ",
        ("ดูผิวด้านนอก", "ดูต่อมใต้ผิว", "บอกกลุ่มสัตว์"),
        "Choices ค and ง of the paper are both false; ง was probably the one meant."),
    47: (10, "four-organs-that-lift-the-pressure", "การปรับความดันเลือดด้วยโซเดียม", "ระบบขับถ่าย",
        "Which ion the body adjusts to bring blood volume and pressure back.", "",
        "เมื่อความดันเลือดต่ำ ไตหลั่งเรนิน ทำให้เกิดแองจิโอเทนซินซึ่งทำให้หลอดเลือดหดตัว และกระตุ้นต่อมหมวกไตให้หลั่งแอลโดสเตอโรนเพื่อเก็บโซเดียมและน้ำ",
        ("หาไต", "ตามเรนิน", "ตามแองจิโอเทนซิน"),
        "The enzyme step in the lungs is left out."),
    48: (10, "read-the-wheel-from-the-middle", "รหัสพันธุกรรม", "สารพันธุกรรม",
        "Which claim about the work of DNA is false.", "",
        "รหัสพันธุกรรมมี 64 รหัส กำหนดกรดอะมิโน 61 รหัส อีก 3 รหัสเป็นรหัสหยุด AUG เป็นรหัสเริ่มต้นและกำหนดเมไทโอนีน",
        ("อ่านตัวแรกที่วงใน", "อ่านตัวที่สองและสาม", "ดูชื่อที่วงนอก"),
        "The wheel shows the standard code; a few genomes differ."),
    49: (11, "template-product-primer", "เอนไซม์สร้างสายพอลินิวคลีโอไทด์", "สารพันธุกรรม",
        "Which claim about transcription in bacteria is right.", "",
        "อาร์เอ็นเอพอลิเมอเรสสร้างอาร์เอ็นเอจากแม่แบบดีเอ็นเอสายเดียวโดยไม่ต้องใช้ไพรเมอร์ ส่วนดีเอ็นเอพอลิเมอเรสต้องใช้ไพรเมอร์",
        ("ดูแม่แบบ", "ดูสายใหม่", "ดูไพรเมอร์"),
        "A few viral RNA copiers do use a primer; most start afresh."),
    50: (11, "find-the-peak-of-the-curve", "เอนไซม์ทนความร้อนกับพีซีอาร์", "เทคโนโลยีทางดีเอ็นเอ",
        "Which enzyme is used to copy DNA many times in a tube.", "",
        "พีซีอาร์ใช้ดีเอ็นเอพอลิเมอเรสจากแบคทีเรียในน้ำพุร้อน ซึ่งทำงานดีที่สุดประมาณ 72 องศาเซลเซียสและทนการต้มแยกสายได้",
        ("หายอดกราฟ", "อ่านอุณหภูมิ", "เทียบกับงานที่ใช้"),
        "Curves are schematic; real heat-loving polymerases also stand short spells at 95 degrees."),
}


def _write(path, data, indent=2):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


def _state():
    done = len(ITEMS)
    return (f"{'COMPLETE' if done == TOTAL else 'PARTIAL'} {done}/{TOTAL}: questions {', '.join(map(str, sorted(ITEMS)))} have independent "
            "solvers, generators and knowledge claims" + ("" if done == TOTAL else "; the other questions are pending")
            + ". The text layer drops some letters; every question is read from rendered pages.")


def main():
    items, digest = [], []
    for number, (page, slug, title, topic, source, figure, statement, steps, note) in sorted(ITEMS.items()):
        key = f"biology.posn2562_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2562",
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
