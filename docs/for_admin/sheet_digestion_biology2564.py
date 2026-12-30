"""Idempotently write the POSN 2564 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2564.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-64-biology.pdf"
SHA256 = "9f3a01bdc5b812b2"
SHEET = "posn2564_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (2, "read-ploidy-from-a-dye", "ปริมาณดีเอ็นเอในเซลล์อัณฑะ", "การแบ่งเซลล์",
        "What the cells in each region of a DNA-content graph are.", "Peaks at 200, 400 and 800 with a low stretch between the last two.",
        "ในอัณฑะ เซลล์แฮพลอยด์มีดีเอ็นเอหนึ่งส่วน เซลล์ก่อนจำลองดีเอ็นเอมีสองส่วน และเซลล์ในระยะโพรเฟส I มีสี่ส่วน ครอสซิงโอเวอร์จึงศึกษาจากเซลล์กลุ่มที่มีสี่ส่วน",
        ("หาค่าของเซลล์แฮพลอยด์", "หารค่าอื่นด้วยค่านั้น", "ระบุระยะ"),
        "The graph is redrawn; the peak heights are not the paper's data."),
    2: (2, "glycolysis-stalls-without-nad", "ไกลโคลิซิสต้องใช้ NAD⁺", "การหายใจระดับเซลล์",
        "Why glycolysis in a cytoplasm extract stops with glucose left.", "",
        "ไกลโคลิซิสในไซโทพลาซึมที่แยกออกมาหยุดเมื่อ NAD⁺ หมด แลกเทตดีไฮโดรจีเนสเปลี่ยน NADH กลับเป็น NAD⁺ จึงสร้าง ATP ต่อได้",
        ("ดูว่ากลูโคสเหลือหรือไม่", "ดูไพรูเวต", "ดูแลกเทต"),
        "Curves are schematic, not measured. Two lactates form from each glucose."),
    3: (3, "what-a-cut-through-a-sperm-shows", "ภาพตัดขวางของสเปิร์ม", "โครงสร้างของเซลล์",
        "Which claim about the parts of a developing sperm is right.", "A sperm taking shape, its whole length, and cuts through the tail.",
        "เซนทริโอลมีไมโครทูบูลเก้าชุดโดยไม่มีคู่กลาง (9+0) ส่วนหางทุกช่วงมีแบบ 9+2 ไมโทคอนเดรียอยู่เฉพาะส่วนกลาง และไดนีนทำให้หางโบก",
        ("นับชุดของไมโครทูบูล", "ดูคู่กลาง", "ดูสิ่งที่หุ้ม"),
        "In some mammals the sperm's distal centriole loses the regular pattern; the paper means the textbook one."),
    4: (3, "where-the-electron-line-stops", "การยับยั้งการถ่ายทอดอิเล็กตรอน", "การหายใจระดับเซลล์",
        "Which claim about blocking the electron transport chain is right.", "",
        "เมื่อโคเอนไซม์ Q หรือไซโทโครม c ถูกยับยั้ง อิเล็กตรอนไหลต่อไม่ได้ จึงไม่เกิดความต่างของโปรตอน ถ้าเยื่อหุ้มรั่ว โปรตอนไหลกลับโดยไม่ผ่านเอนไซม์สร้าง ATP",
        ("ไล่เส้นทางอิเล็กตรอน", "ดูโปรตอน", "ดูเอนไซม์สร้าง ATP"),
        "For ง, complex I and III can pump only until the carriers before the block are full; the solver treats the steady state."),
    5: (4, "name-a-cell-part-by-its-proteins", "แถบโปรตีนกับส่วนของเซลล์", "โครงสร้างของเซลล์",
        "Which cell part each lane of a protein blot came from.", "Five lanes tested for five marker proteins.",
        "ส่วนของเซลล์ระบุได้จากโปรตีนที่พบมาก ฮิสโทนอยู่กับดีเอ็นเอในนิวเคลียส เคราทินอยู่ในไซโทสเกเลตัน HSP90 อยู่ในไซโทซอล และโปรตีนปั๊มอยู่ที่เยื่อหุ้ม",
        ("หาแถบเข้มที่สุด", "อ่านชื่อโปรตีน", "ระบุส่วนของเซลล์"),
        "The paper lists calreticulin as a membrane protein; it is mainly dissolved inside the ER, so the plate uses the Na/K pump."),
    6: (4, "shorter-time-means-faster-breathing", "อุณหภูมิกับการหายใจของเมล็ด", "การหายใจระดับเซลล์",
        "What a graph of dye-change time against temperature shows about sprouting beans.", "Bars at 0, 15, 28, 45 and 60 degrees: 35, 19, 16, 4 and 14 minutes.",
        "อัตราการหายใจของเมล็ดแปรผกผันกับเวลาที่สารละลายเปลี่ยนสี สูงที่สุดใกล้อุณหภูมิที่เหมาะสมของเอนไซม์ และลดลงเมื่อร้อนเกินไป",
        ("อ่านเวลา", "กลับเป็นอัตรา", "เทียบกับอุณหภูมิ"),
        "Option ง holds if all tubes end at the same time. If each ends when its own dye changes, equal CO2 has been made and the oxygen left would be the same; the other options are still wrong."),
    7: (5, "four-giant-molecules-by-shape", "สารโมเลกุลใหญ่ในสิ่งมีชีวิต", "สารชีวโมเลกุล",
        "Which claim about four drawn macromolecules is right.", "Glycogen, cellulose, DNA and a proteoglycan aggregate.",
        "ไกลโคเจนเป็นกลูโคสแตกแขนงในสัตว์ เซลลูโลสเป็นกลูโคสสายตรงในพืช ดีเอ็นเอพบในทั้งพืชและสัตว์ ส่วนโปรทีโอไกลแคนมีแกนโปรตีนกับสายคาร์โบไฮเดรตในกระดูกอ่อน",
        ("ดูหน่วยย่อย", "ดูการแตกแขนง", "ระบุแหล่งที่พบ"),
        "Option ง is arguable: some books class proteoglycans among the glycoproteins. Sea squirts, animals that make cellulose, are left out."),
    8: (5, "virus-bacterium-onion-cheek", "ไวรัส โพรแคริโอต และยูแคริโอต", "โครงสร้างของเซลล์",
        "Which claim comparing a virus, a bacterium, hydra, onion root and cheek cells is right.", "",
        "ไวรัสไม่ใช่เซลล์ แบคทีเรียเป็นเซลล์ที่ไม่มีเยื่อหุ้มนิวเคลียสและมีผนังเพปทิโดไกลแคน เซลล์พืชมีนิวเคลียสและผนังเซลลูโลส เซลล์สัตว์มีนิวเคลียสแต่ไม่มีผนัง",
        ("ดูว่าเป็นเซลล์หรือไม่", "หานิวเคลียส", "หาผนังเซลล์"),
        "Sizes are not to one scale; a virus is far smaller than any cell."),
    9: (5, "two-doses-from-the-mother", "แอลลีลในเอนโดสเปิร์ม", "พันธุศาสตร์ของเมนเดล",
        "Which claim about a six-gene cross and its endosperm is false.", "",
        "เอนโดสเปิร์มมีโครโมโซมสามชุด โพลาร์นิวเคลียสสองอันมีแอลลีลเหมือนไข่ จึงได้จากแม่สองชุดที่เหมือนกัน และจากพ่อหนึ่งชุด",
        ("แยกแอลลีลจากแม่", "หาแอลลีลจากพ่อ", "เทียบกับเอ็มบริโอ"),
        "The usual seven-celled embryo sac is assumed."),
    10: (6, "one-sample-three-tests", "การทดสอบสารชีวโมเลกุล", "สารชีวโมเลกุล",
        "What the food tests and the formula say about substance X and glutathione.", "A table of three tests and the formula of glutathione.",
        "สารที่ให้ผลบวกกับเบเนดิกต์และไบยูเรตมีทั้งน้ำตาลรีดิวซ์และพันธะเพปไทด์ กลูตาไทโอนมีกรดแอมิโนสามหน่วยต่อกันด้วยพันธะแบบเพปไทด์สองพันธะ และสร้างโดยเอนไซม์ ไม่ได้แปลรหัสจากยีน",
        ("อ่านผลเบเนดิกต์", "อ่านผลไบยูเรต", "อ่านผลกระดาษ"),
        "One bond of glutathione uses the side chain of glutamate, so strictly it is a gamma-peptide bond."),
    11: (6, "does-this-uptake-need-atp", "การลำเลียงสารเมื่อขาด ATP", "การลำเลียงสารผ่านเซลล์",
        "How red cells and gut cells take in a charged substance, with and without an ATP poison.", "A table: outside level falls in both cells, but not in gut cells given the poison.",
        "สารมีประจุผ่านชั้นไขมันโดยตรงไม่ได้ ต้องใช้โปรตีนที่เยื่อหุ้ม ถ้าหยุดเมื่อขาด ATP เป็นการลำเลียงแบบใช้พลังงาน ถ้าไม่หยุดเป็นการแพร่แบบฟาซิลิเทต",
        ("ดูกราฟเมื่อไม่มีสารยับยั้ง", "ดูกราฟเมื่อมีสารยับยั้ง", "เปรียบเทียบ"),
        "Percentages are chosen for the plate."),
    12: (7, "five-centimetres-for-each-allele", "ความยาวก้านใบแบบพอลิยีน", "ลักษณะที่นอกเหนือกฎของเมนเดล",
        "Which claim about leaf-stalk length set by three genes is right.", "",
        "ลักษณะที่ควบคุมด้วยยีน 3 คู่แบบบวกสะสมมีฟีโนไทป์ 7 แบบ ลูกของเฮเทอโรไซกัส 3 คู่ไม่มีแอลลีลเด่นเลยด้วยโอกาส 1/64 และมีความยาวตรงกลางด้วยโอกาส 20/64",
        ("นับแอลลีลเด่น", "คูณด้วย 5", "บวก 30"),
        "Seven genotypes give 45 cm, not four."),
    13: (7, "two-diseases-on-one-x", "ยีนสองตำแหน่งบนโครโมโซม X", "ลักษณะที่นอกเหนือกฎของเมนเดล",
        "Which claim about a family with two X-linked diseases is false.", "An X chromosome with both genes near one end.",
        "ยีนที่อยู่ชิดกันบนโครโมโซม X ถ่ายทอดไปด้วยกัน ลูกชายได้รับ X จากแม่แท่งเดียว จึงเป็นโรคตามแอลลีลบนแท่งนั้น พ่อที่เป็นโรคจากแอลลีลเด่นบน X ส่งโรคให้ลูกสาวทุกคน",
        ("ดูโครโมโซม X", "อ่านแอลลีลแต่ละตำแหน่ง", "ระบุโรค"),
        "Real fragile X inheritance depends on repeat number and is not always shown; the paper's simple rule is used."),
    14: (7, "waves-along-the-whole-gut", "ส่วนต่าง ๆ ของทางเดินอาหาร", "ระบบย่อยอาหาร",
        "Where in the human gut peristalsis is found.", "",
        "เพอริสทัลซิสเกิดตลอดทางเดินอาหารตั้งแต่หลอดอาหาร กระเพาะอาหาร ลำไส้เล็ก ถึงลำไส้ใหญ่ การดูดซึมสารอาหารส่วนใหญ่เกิดที่ลำไส้เล็ก",
        ("ไล่ตามทางเดินอาหาร", "ดูรูปร่าง", "จับคู่กับหน้าที่"),
        "The pancreas and gall bladder are left out."),
    15: (8, "four-chambers-of-a-cow", "กระเพาะของสัตว์เคี้ยวเอื้อง", "ระบบย่อยอาหาร",
        "Which chamber of a ruminant holds the microbes that digest cellulose.", "",
        "ในรูเมนมีจุลินทรีย์ย่อยเซลลูโลสเป็นส่วนใหญ่ เรติคูลัมมีผนังคล้ายรวงผึ้ง โอมาซัมดูดน้ำ และอะโบมาซัมเป็นกระเพาะจริงที่สร้างเพปซิน",
        ("หาส่วนที่ใหญ่ที่สุด", "ดูลายผนัง", "ไล่ไปทางลำไส้"),
        "The reticulum shares microbes with the rumen; the rumen is the expected answer."),
    16: (8, "one-dose-in-men-two-in-women", "ศีรษะล้านและตาบอดสี", "ลักษณะที่นอกเหนือกฎของเมนเดล",
        "Which claim about a family with baldness and colour blindness is right.", "",
        "ศีรษะล้านขึ้นกับเพศ ชายที่เป็นเฮเทอโรไซกัสศีรษะล้านแต่หญิงไม่ล้าน ตาบอดสีเป็นแอลลีลด้อยบนโครโมโซม X ชายจึงแสดงออกเมื่อมีเพียงแอลลีลเดียว",
        ("ดูโครโมโซมเพศ", "นับ B₁", "อ่านแอลลีลบน X"),
        "The two genes are on different chromosomes, so their chances multiply."),
    17: (8, "match-the-enzyme-to-the-cut", "เอนไซม์กับสารที่ย่อย", "ระบบย่อยอาหาร",
        "Which row of a table of digestive enzymes is right.", "",
        "อะไมเลสจากตับอ่อนย่อยแป้งเป็นมอลโทสในดูโอดีนัม มอลเทสที่ผนังลำไส้เล็กย่อยมอลโทสเป็นกลูโคส ทริปซินจากตับอ่อนย่อยโปรตีน และไลเพสย่อยไขมัน ส่วนน้ำดีไม่ใช่เอนไซม์",
        ("ระบุสารตั้งต้น", "ระบุสารที่ได้", "จับคู่เอนไซม์"),
        "Pancreatic lipase leaves some monoglycerides; the plate shows full breakdown as in the paper."),
    18: (8, "pushed-in-or-pulled-in", "การหายใจของสัตว์", "ระบบหายใจ",
        "Which claim about how animals breathe is right.", "",
        "สัตว์สะเทินน้ำสะเทินบกดันอากาศเข้าปอดด้วยความดันบวก สัตว์เลี้ยงลูกด้วยนมดึงอากาศเข้าโดยกะบังลมและกล้ามเนื้อซี่โครงหดตัว นกมีถุงลม และแมลงใช้ท่อลม",
        ("หาทางเข้าของอากาศ", "ดูแรงที่ใช้", "ดูอวัยวะแลกเปลี่ยนแก๊ส"),
        "Animals are not drawn to one scale."),
    19: (8, "the-vein-with-the-most-oxygen", "หลอดเลือดที่ต่อกับหัวใจ", "ระบบหมุนเวียนเลือด",
        "Which vessel carries blood richest in oxygen.", "",
        "หลอดเลือดพัลโมนารีเวนนำเลือดจากปอดเข้าหัวใจ จึงมีออกซิเจนสูงที่สุด ส่วนพัลโมนารีอาร์เทอรีนำเลือดที่มีออกซิเจนต่ำไปปอด",
        ("หาปอดและหัวใจ", "ดูทิศของลูกศร", "ดูสีของเลือด"),
        "Oxygen values are typical saturations, rounded."),
    20: (9, "what-each-defending-cell-does", "เซลล์ในระบบภูมิคุ้มกัน", "ระบบภูมิคุ้มกัน",
        "Which claim about helper T cells is right.", "",
        "เซลล์ทีผู้ช่วยมี CD4 และหลั่งไซโตไคน์กระตุ้นเซลล์บีและเซลล์ทีอื่น เซลล์ทีที่ทำลายเซลล์ติดเชื้อมี CD8 แมโครฟาจนำเสนอแอนติเจน และเซลล์พลาสมาสร้างแอนติบอดี",
        ("ดูสิ่งที่ปล่อยออกมา", "ดูเซลล์เป้าหมาย", "ระบุชนิด"),
        "Cells and antibodies are not to one scale."),
    21: (9, "the-second-meeting-is-faster", "แอนติบอดีและเซลล์ความจำ", "ระบบภูมิคุ้มกัน",
        "Which claim about antibodies is right.", "",
        "เมื่อพบแอนติเจนเดิมอีกครั้ง เซลล์ความจำแบ่งตัวและเปลี่ยนเป็นเซลล์พลาสมา จึงสร้างแอนติบอดีได้เร็วและมากกว่าครั้งแรก แอนติบอดีหนึ่งโมเลกุลรูปตัว Y มีบริเวณจับแอนติเจนสองตำแหน่ง",
        ("หาวันที่ได้รับเชื้อ", "เทียบความสูงของยอด", "ดูระยะเวลา"),
        "The curve is schematic, not data."),
    22: (9, "four-ways-out-of-seed-sleep", "การทำลายการพักตัวของเมล็ด", "การตอบสนองของพืช",
        "Which claim about seed dormancy is right.", "",
        "การพักตัวของเมล็ดเกิดจากเปลือกแข็งหรือสารยับยั้ง ไฟป่าทำให้เปลือกแตก น้ำล้างสารยับยั้ง ทางเดินอาหารของสัตว์ทำให้เปลือกบางลง ส่วนโกงกางงอกบนต้นแม่โดยไม่พักตัว",
        ("ดูเปลือกเมล็ด", "ดูสารยับยั้ง", "ระบุวิธี"),
        "ข follows Thai school books. In the field takhian seeds sprout within days and do not need fire, so the plate shows only an unnamed hard-coated seed."),
    23: (9, "tropic-or-nastic", "การเคลื่อนไหวของพืช", "การตอบสนองของพืช",
        "Which plant movement is nastic.", "",
        "ทรอปิกมูฟเมนต์มีทิศสัมพันธ์กับสิ่งเร้า เช่น หลอดเรณูงอกเข้าหาสารเคมี มือเกาะพันหลัก รากงอกเข้าหาน้ำ ส่วนการหุบของใบไมยราบมีทิศเดิมเสมอ จึงเป็นนาสติกมูฟเมนต์",
        ("หาสิ่งเร้า", "ดูทิศการเคลื่อนไหว", "ระบุแบบ"),
        "Plants are not drawn to one scale."),
    24: (9, "auxin-hides-from-the-light", "ออกซินกับการเอนเข้าหาแสง", "การตอบสนองของพืช",
        "Which claim about a shoot bending to the light is false.", "A potted plant bending to the sun, with A at the tip and B at the roots.",
        "แสงจากด้านข้างทำให้ออกซินที่ปลายยอดเคลื่อนไปด้านที่ไม่ได้รับแสง เซลล์ด้านนั้นยืดตัวมากกว่า ยอดจึงเอนเข้าหาแสง ออกซินลำเลียงจากยอดลงสู่ราก",
        ("หาทิศของแสง", "นับออกซินสองด้าน", "ดูการเอน"),
        "Dots show relative auxin, not counts."),
    25: (10, "showy-parts-that-are-not-petals", "ใบประดับของดอก", "การสืบพันธุ์ของพืชดอก",
        "Which pair of plants has bracts at the flowers.", "",
        "ใบประดับเป็นใบที่เปลี่ยนรูปมารองรับดอกหรือช่อดอก เช่น ใบสีสดของเฟื่องฟ้า จานรองช่อของหน้าวัว และกาบปลีกล้วย ส่วนสีสดของดอกมะเขือเป็นกลีบดอก",
        ("หาดอกจริง", "ดูตำแหน่งของส่วนที่มีสี", "ระบุว่าเป็นกลีบหรือใบประดับ"),
        "ข is arguable: anthurium has a bract, and peacock flower has small ones that drop early. ก is the expected key."),
    26: (10, "how-plants-meet-four-stresses", "การตอบสนองต่อความเครียดของพืช", "การตอบสนองของพืช",
        "Which claim about plants under stress is false.", "",
        "เมื่อแล้ง กรดแอบไซซิกทำให้ปากใบปิด เมื่อน้ำท่วม เอทิลีนทำให้เกิดช่องอากาศในราก เมื่อดินเค็ม รากสะสมสารละลาย และเมื่อหนาว เยื่อหุ้มเซลล์มีกรดไขมันไม่อิ่มตัวเพิ่มขึ้น",
        ("ระบุอวัยวะในภาพ", "ดูสิ่งที่เปลี่ยน", "จับคู่กับสภาวะ"),
        "Bent tails stand for unsaturated fatty acids."),
    27: (10, "eight-nuclei-seven-cells", "จำนวนนิวเคลียสในถุงเอ็มบริโอ", "การสืบพันธุ์ของพืชดอก",
        "How many nuclei and cells a ripe embryo sac has.", "",
        "เมกะสปอร์แบ่งไมโทซิส 3 ครั้งได้ 8 นิวเคลียส แล้วแบ่งเป็น 7 เซลล์ เพราะเซลล์กลางมีโพลาร์นิวเคลียสสองอัน",
        ("นับนิวเคลียส", "หาจำนวนครั้งที่แบ่ง", "นับเซลล์"),
        "The common Polygonum type is drawn."),
    28: (10, "count-flowers-then-ovaries", "ผลเดี่ยว ผลกลุ่ม และผลรวม", "การสืบพันธุ์ของพืชดอก",
        "Which statements about lotus fruit are right.", "",
        "ผลกลุ่มเกิดจากดอกเดียวที่มีหลายรังไข่ เช่น บัวหลวง ซึ่งผลเล็ก ๆ ฝังอยู่ในฐานรองดอก ผลละหนึ่งเมล็ด ผลรวมเกิดจากหลายดอก เช่น สับปะรด ผลเดี่ยวเกิดจากหนึ่งดอกหนึ่งรังไข่",
        ("นับดอก", "นับรังไข่ในดอก", "นับเมล็ด"),
        "A common receptacle holds many flowers, as in a sunflower head; a lotus has one flower on its receptacle."),
    29: (11, "inside-an-anther", "โครงสร้างภายในอับเรณู", "การสืบพันธุ์ของพืชดอก",
        "Which statements about an anther cut across are right.", "An anther with four sacs; an arrow points into one.",
        "อับเรณูมีถุงเรณู 4 ถุง ภายในมีไมโครสปอร์มาเทอร์เซลล์ที่มีโครโมโซม 2 ชุด ล้อมด้วยทาพีตัมที่ให้อาหาร อับเรณูอยู่บนก้านชูอับเรณูในวงเกสรเพศผู้",
        ("นับถุงเรณู", "ดูเซลล์ข้างใน", "ดูชั้นที่ล้อม"),
        "Walls are simplified to a few layers."),
    30: (11, "where-myelin-lies-on-a-neuron", "ส่วนประกอบของเซลล์ประสาท", "ระบบประสาท",
        "Which claim about the regions of a drawn neuron is right.", "A multipolar neuron with regions A to D.",
        "เยื่อไมอีลินหุ้มเฉพาะแอกซอน นิสเซิลบอดีอยู่ในตัวเซลล์และเดนไดรต์ แอกชันโพเทนเชียลเริ่มที่โคนแอกซอน และเซลล์ที่มีหลายแขนงเรียกว่าเซลล์ประสาทหลายขั้ว",
        ("หาตัวเซลล์", "หาแอกซอน", "ดูปลาย"),
        "The axon is shortened."),
    31: (11, "when-the-clearing-enzyme-stops", "ความผิดปกติที่ไซแนปส์", "ระบบประสาท",
        "Which claim about transmitters is right.", "",
        "เอนไซม์อะซิติลโคลีนเอสเทอเรสสลายอะซิติลโคลีนในช่องไซแนปส์ ถ้าถูกยับยั้ง สารสื่อประสาทจะค้างอยู่และกระตุ้นเซลล์ต่อเนื่อง",
        ("หาสารสื่อประสาท", "หาเอนไซม์", "ดูตัวรับและไอออน"),
        "Continued exposure later makes receptors unresponsive; the plate shows the first effect."),
    32: (12, "white-round-grey-in-the-cord", "เนื้อขาวและเนื้อเทา", "ระบบประสาท",
        "Which nervous system has white matter.", "",
        "เนื้อขาวคือกลุ่มแอกซอนที่มีไมอีลินในระบบประสาทส่วนกลาง ในไขสันหลังเนื้อขาวล้อมรอบเนื้อเทาซึ่งมีตัวเซลล์ประสาท นอกไขสันหลังเรียกว่าเส้นประสาทและปมประสาท",
        ("หาขอบไขสันหลัง", "แยกด้านในกับด้านนอก", "ดูตัวเซลล์"),
        "Axons are drawn far larger than life."),
    33: (12, "read-the-pupil-and-the-pulse", "ผลของระบบประสาทอัตโนวัติ", "ระบบประสาท",
        "Which nervous system is behind freezing in fright.", "",
        "ระบบซิมพาเทติกทำให้รูม่านตาขยายและหัวใจเต้นเร็ว ระบบพาราซิมพาเทติกทำให้รูม่านตาหดและหัวใจเต้นช้า ยาหยอดตาหรือแสงมีผลเฉพาะที่ตา",
        ("วัดรูม่านตา", "นับการเต้นของหัวใจ", "เทียบกับปกติ"),
        "In a real freeze both systems are active; the slowed heart is the parasympathetic part and ง is the expected key."),
    34: (12, "speaking-is-planned-in-front", "บริเวณของสมองที่เกี่ยวกับการพูด", "ระบบประสาท",
        "Which lobe is hurt when a patient knows the words but cannot say them.", "",
        "บริเวณโบรคาในสมองส่วนหน้าควบคุมการเปล่งคำพูด บริเวณเวอร์นิเกในสมองส่วนขมับทำให้เข้าใจคำพูด สมองส่วนท้ายทอยรับภาพ และส่วนข้างรับสัมผัส",
        ("ระบุสิ่งที่ผู้ป่วยทำไม่ได้", "หาบริเวณที่ทำหน้าที่นั้น", "อ่านหมายเลข"),
        "Edges of the areas are approximate."),
    35: (12, "number-the-head-nerves", "เส้นประสาทสมอง", "ระบบประสาท",
        "Which cranial nerve serves hearing.", "",
        "เส้นประสาทสมองคู่ที่ 8 นำความรู้สึกได้ยินและการทรงตัวจากหูชั้นใน คู่ที่ 2 นำภาพจากเรตินา คู่ที่ 3 ควบคุมกล้ามเนื้อลูกตา และคู่ที่ 5 รับความรู้สึกจากใบหน้า",
        ("ดูอวัยวะที่เส้นประสาทไปถึง", "ระบุหน้าที่", "จับคู่กับหมายเลข"),
        "Nerve V also moves the chewing muscles."),
    36: (12, "which-part-times-the-breath", "ไฮโพทาลามัสและเมดัลลา", "ระบบประสาท",
        "Which body function the hypothalamus does not control.", "",
        "เมดัลลาเป็นศูนย์ควบคุมจังหวะการหายใจ ไฮโพทาลามัสควบคุมอุณหภูมิ ความหิว ความกระหายน้ำ และมีผลต่อหัวใจและความดันเลือดผ่านระบบประสาทอัตโนวัติ",
        ("หาทาลามัส", "หาส่วนที่อยู่ใต้ลงมา", "ไล่ตามก้านสมอง"),
        "The medulla also holds the heart and vessel centres; school books still list heart beat and blood pressure under the hypothalamus."),
    37: (12, "rods-go-quiet-in-the-light", "ศักย์เยื่อเซลล์รูปแท่งเมื่อได้รับแสง", "อวัยวะรับความรู้สึก",
        "Which claim about the eye is right.", "",
        "ในที่มืดเซลล์รูปแท่งมีช่องโซเดียมเปิดและศักย์ประมาณ −40 มิลลิโวลต์ เมื่อได้รับแสงช่องปิด ศักย์จึงเป็นลบมากขึ้น เรียกว่าไฮเพอร์โพลาไรเซชัน",
        ("อ่านศักย์เริ่มต้น", "ดูทิศที่เปลี่ยน", "ดูค่าสุดท้าย"),
        "Voltages are typical round values; traces are schematic."),
    38: (12, "viruses-with-dna-or-rna", "เซลล์กับไวรัส", "อาณาจักรมอเนอรา",
        "Which claim about bacteria, archaea and viruses is false.", "",
        "ไวรัสไม่มีโครงสร้างเป็นเซลล์และมีสารพันธุกรรมเป็น DNA หรือ RNA อย่างใดอย่างหนึ่ง แบคทีเรียและอาร์เคียเป็นเซลล์ที่ไม่มีเยื่อหุ้มนิวเคลียส",
        ("ดูว่าเป็นเซลล์หรือไม่", "หานิวเคลียส", "ดูชนิดสารพันธุกรรม"),
        "Not to one scale: a phage is far smaller than a bacterium."),
    39: (13, "name-a-fungus-by-its-spores", "กลุ่มของฟังไจกับสปอร์", "อาณาจักรฟังไจ",
        "Which claim about groups of fungi is false.", "",
        "ราดำมีไฮฟาไม่มีผนังกั้นและสร้างไซโกสปอร์ เห็ดและราสนิมสร้างเบสิดิโอสปอร์บนเบสิเดียม ราถ้วยสร้างแอสโคสปอร์ในแอสคัส ไคทริดมีสปอร์ที่มีแฟลเจลลัม",
        ("ดูที่เกิดสปอร์", "นับสปอร์", "ระบุกลุ่ม"),
        "Walls form only where reproductive parts are cut off from a mould's hypha."),
    40: (13, "shell-legs-and-blood", "ลักษณะของไฟลัมสัตว์", "ความหลากหลายของสิ่งมีชีวิต",
        "Which group an animal with a chitin shell, jointed limbs and open blood flow belongs to.", "",
        "อาร์โทรพอดมีโครงร่างแข็งภายนอกที่มีไคทิน รยางค์เป็นข้อต่อ และระบบเลือดเปิด มอลลัสก์มีเท้ากล้ามเนื้อ แอนเนลิดมีระบบเลือดปิด เอไคโนเดิร์มมีระบบท่อน้ำ",
        ("ดูสิ่งปกคลุม", "ดูรยางค์", "ระบุไฟลัม"),
        "Animals are not drawn to one scale."),
    41: (13, "the-helper-inside-a-termite", "ความหลากหลายของโพรทิสต์", "อาณาจักรโพรทิสตา",
        "Which claim about groups of protists is false.", "",
        "ไตรโคนิมฟาในลำไส้ปลวกช่วยย่อยเซลลูโลสและได้อาหารกับที่อยู่ จึงเป็นภาวะพึ่งพา ราเมือกมีระยะพลาสโมเดียม วอลวอกซ์เป็นโคโลนี ไดอะตอมและเคลป์มีคลอโรฟิลล์เอและแคโรทีนอยด์",
        ("ดูจำนวนเซลล์", "ดูที่อยู่อาศัย", "ระบุชนิด"),
        "Protists are not drawn to one scale."),
    42: (13, "one-set-below-two-above", "วัฏจักรชีวิตของมอสและเมล็ดของพืช", "ความหลากหลายของสิ่งมีชีวิต",
        "Which claim about a moss, a ginkgo seed, a vascular bundle and a longan is false.", "A moss with stalk and leafy part numbered; a ginkgo seed; a vascular bundle; a cut longan.",
        "ต้นมอสสีเขียวเป็นแกมีโทไฟต์มีโครโมโซมชุดเดียว ก้านและแคปซูลเป็นสปอโรไฟต์มีสองชุด มอสไม่มีเนื้อเยื่อลำเลียง แปะก๊วยมีเมล็ดเปลือยซึ่งดูคล้ายผล ส่วนลำไยมีเมล็ดอยู่ในผล",
        ("แยกพืชไม่มีเมล็ดกับมีเมล็ด", "หาชุดโครโมโซม", "ดูสิ่งที่หุ้มเมล็ด"),
        "The food store inside a ginkgo seed has one set; its embryo and coats have two."),
    43: (14, "hydra-has-two-ways-to-multiply", "การดำรงชีวิตของไฮดรา", "ความหลากหลายของสิ่งมีชีวิต",
        "Which claim about a drawn hydra is false.", "A hydra with a bud and dark tentacles.",
        "ไฮดราสืบพันธุ์ได้ทั้งแบบแตกหน่อและแบบอาศัยเพศ ย่อยอาหารในช่องแกสโตรวาสคิวลาร์ซึ่งมีช่องเปิดทางเดียว และมีเนื้อเยื่อสองชั้น",
        ("ดูข้างลำตัว", "ดูช่องปาก", "ระบุกิจกรรม"),
        "Digestion begins outside the cells and is finished inside them."),
    44: (14, "four-answers-to-the-cold", "การตอบสนองต่อความเย็น", "ระบบต่อมไร้ท่อ",
        "Which responses of the body to cold are right.", "",
        "เมื่อหนาว ระบบซิมพาเทติกทำให้หลอดเลือดที่ผิวหนังหดตัว ต่อมหมวกไตหลั่งเอพิเนฟริน ต่อมไทรอยด์หลั่งฮอร์โมนเพิ่มเมแทบอลิซึม และกล้ามเนื้อสั่น",
        ("ระบุอวัยวะ", "ดูสิ่งที่หลั่งหรือหดตัว", "บอกผลต่อความร้อน"),
        "In adult people the thyroid's answer is slow and small."),
    45: (14, "what-pushes-through-the-filter", "แรงดันกรองที่โกลเมอรูลัส", "ระบบขับถ่าย",
        "Which statements about filtering in the glomerulus are right.", "",
        "โกลเมอรูลัสไม่ยอมให้เม็ดเลือดและโปรตีนส่วนใหญ่ผ่าน โดยขึ้นกับขนาดและประจุ แรงดันกรองสุทธิเท่ากับแรงดันเลือดลบแรงดันในแคปซูลและแรงดึงของโปรตีน แรงดันในท่อไตที่เพิ่มขึ้นจึงลดการกรอง",
        ("อ่านแรงดันเลือด", "ลบแรงที่ต้านทั้งสอง", "เปรียบเทียบ"),
        "Pressures are round teaching values."),
    46: (14, "potassium-in-sodium-out", "อิเล็กโทรไลต์ในเซลล์และนอกเซลล์", "การลำเลียงสารผ่านเซลล์",
        "Which statements about ions in and around cells are right.", "",
        "โพแทสเซียมเป็นไอออนบวกหลักในไซโทซอล โซเดียมเป็นไอออนบวกหลักและคลอไรด์เป็นไอออนลบหลักในของเหลวนอกเซลล์",
        ("ดูประจุ", "นับในเซลล์", "นับนอกเซลล์"),
        "Each dot stands for about 10 mmol per litre."),
    47: (15, "adh-saves-water", "ADH กับปริมาณปัสสาวะ", "ระบบขับถ่าย",
        "Which claim about ADH and aldosterone is right.", "",
        "เมื่อร่างกายขาดน้ำ ต่อมใต้สมองส่วนหลังหลั่ง ADH มากขึ้น ท่อรวมดูดน้ำกลับมากขึ้น ปัสสาวะจึงน้อยและเข้มข้น ส่วนการได้รับโซเดียมมากทำให้แอลโดสเตอโรนลดลง",
        ("นับ ADH ในเลือด", "ดูช่องน้ำที่ท่อรวม", "อ่านปริมาณปัสสาวะ"),
        "Urine rates are chosen for the plate."),
    48: (15, "dna-decides-the-next-virus", "ไวรัสที่มี DNA และโปรตีนต่างชนิดกัน", "อาณาจักรมอเนอรา",
        "What DNA and coat the young of a mixed virus have.", "",
        "ไวรัสส่งสารพันธุกรรมเข้าสู่เซลล์ให้อาศัย สารพันธุกรรมนั้นกำหนดทั้ง DNA และโปรตีนหุ้มของไวรัสรุ่นถัดไป โปรตีนหุ้มเดิมจึงไม่มีผลต่อรุ่นลูก",
        ("ดูชนิดของ DNA", "DNA กำหนดโปรตีนหุ้ม", "ระบุรุ่นถัดไป"),
        "Colours mark the type only."),
    49: (15, "one-trna-one-amino-acid", "การแสดงออกของยีนในยูแคริโอต", "สารพันธุกรรม",
        "Which claim about making protein in yeast is false.", "",
        "tRNA หนึ่งชนิดนำกรดอะมิโนได้ชนิดเดียว แต่กรดอะมิโนหนึ่งชนิดอาจมีหลายโคดอน การแปลรหัสไปในทิศ 5′ ไป 3′ และ pre-mRNA ต้องผ่านการตัดแต่งก่อน",
        ("หาสารตั้งต้น", "ดูสิ่งที่ได้", "ระบุขั้นตอน"),
        "Few yeast genes have introns, but every message is still capped and tailed."),
    50: (15, "pipe-cells-side-by-side", "เซลล์ในเนื้อเยื่อลำเลียง", "เนื้อเยื่อพืช",
        "What ripe sieve tube members and vessel members share.", "",
        "หลอดตะแกรงและเวสเซลที่เจริญเต็มที่ไม่มีนิวเคลียสและมีผนังปฐมภูมิเหมือนกัน แต่เวสเซลมีผนังทุติยภูมิและปลายเปิดทะลุ ส่วนหลอดตะแกรงมีแผ่นตะแกรงและยังมีชีวิต",
        ("หานิวเคลียส", "ดูความหนาของผนัง", "ดูปลายเซลล์"),
        "Cells are not drawn to one scale."),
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
        key = f"biology.posn2564_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2564",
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
