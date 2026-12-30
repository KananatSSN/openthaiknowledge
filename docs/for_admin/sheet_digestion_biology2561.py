"""Idempotently write the POSN 2561 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2561.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-61-biology.pdf"
SHA256 = "5ce57ba471b068d9"
SHEET = "posn2561_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (1, "hairs-that-wave-stand-on-tubules", "เซลล์ที่มีซิเลีย", "โครงสร้างของเซลล์",
        "Which claim about an electron micrograph of a ciliated cell is right.", "Electron micrograph: mitochondria, a tight junction, the cell membrane and long projections marked A.",
        "ซิเลียมีไมโครทูบูลเป็นแกนจึงโบกพัดได้ ส่วนไมโครวิลไลมีแอกทินค้ำและโบกพัดเองไม่ได้",
        ("หาส่วนที่ยื่นจากผิวเซลล์", "ดูว่ามีแกนยาวหรือไม่", "บอกชนิดของเส้นใย"),
        "Cilia are drawn with three lines; a real one has nine outer pairs and two central tubules."),
    2: (1, "which-events-need-the-golgi-body", "เหตุการณ์ในเซลล์กับออร์แกเนลล์", "โครงสร้างของเซลล์",
        "Which of four activities involve the Golgi apparatus.", "",
        "กอลจิบอดีบรรจุเอนไซม์ลงในไลโซโซม และบรรจุโปรตีนที่จะส่งออกนอกเซลล์ ส่วนการถอดรหัสเกิดในนิวเคลียส",
        ("ดูว่าเกิดที่ใด", "ดูทิศการเคลื่อนที่", "จับคู่กับออร์แกเนลล์"),
        "Proteins for export are made on the rough ER and pass through the Golgi body."),
    3: (2, "four-fuels-join-one-road", "สารอาหารกับการหายใจระดับเซลล์", "การหายใจระดับเซลล์",
        "Which claim about cell respiration is right.", "",
        "กลูโคส กลีเซอรอล กรดไขมัน และกรดอะมิโน เข้าสู่การหายใจระดับเซลล์ได้ แต่เข้าคนละจุด",
        ("นับคาร์บอนและดูไนโตรเจน", "ตามลูกศร", "บอกจุดที่เข้าร่วม"),
        "Different amino acids enter at different places; the plate shows one of them. Isolated inner membranes can still make ATP if protons are supplied."),
    4: (2, "four-carbons-and-nadh-means-krebs", "ปฏิกิริยาในไซโทซอลและไมโทคอนเดรีย", "การหายใจระดับเซลล์",
        "Which reaction takes place in mitochondria.", "",
        "มาเลตเปลี่ยนเป็นออกซาโลแอซีเตตพร้อมสร้าง NADH ในเมทริกซ์ของไมโทคอนเดรีย ส่วนปฏิกิริยาที่สารมีหมู่ฟอสเฟตเป็นขั้นของไกลโคลิซิสในไซโทซอล",
        ("นับคาร์บอน", "ดูหมู่ฟอสเฟต", "ดูสารช่วยที่ใช้และได้"),
        "A form of the malate enzyme also works in the cytosol; the paper means the Krebs cycle."),
    5: (2, "no-oxygen-shuts-the-mitochondrion-door", "เซลล์ที่ขาดออกซิเจน", "การหายใจระดับเซลล์",
        "Which reaction is least likely when a cell has no oxygen.", "",
        "เมื่อขาดออกซิเจน NADH ในไมโทคอนเดรียสะสมจนไพรูเวตไม่ถูกเปลี่ยนเป็นแอซีทิลโคเอ แต่ไกลโคลิซิสยังเดินได้เพราะการสร้างแลกเตตคืน NAD+",
        ("แยกไซโทซอลกับไมโทคอนเดรีย", "ดูว่าใครคืน NAD+", "หาขั้นที่หยุด"),
        "The first arrow stands for five enzyme steps that use two ATP."),
    6: (2, "protons-must-pile-up-outside-the-matrix", "ความต่างของ pH กับการสร้าง ATP", "การหายใจระดับเซลล์",
        "Reading a table of pH on both sides of the inner membrane in three solutions.", "A table: X 7 and 5, Y 7 and 7, Z 5 and 7 for the intermembrane space and the matrix.",
        "ไมโทคอนเดรียสร้าง ATP ได้เมื่อช่องระหว่างเยื่อหุ้มเป็นกรดกว่าเมทริกซ์ โปรตอนจึงไหลกลับผ่าน ATP synthase",
        ("เทียบ pH สองด้าน", "บอกทิศที่โปรตอนไหล", "ดูว่าเอนไซม์เปิดอยู่หรือไม่"),
        "Dot counts show which side is more acid, not a true hundredfold ratio."),
    7: (3, "count-the-cells-then-look-for-pairs", "ไมโอซิสในการสร้างไมโครสปอร์", "การแบ่งเซลล์",
        "Which row describes three micrographs of microspore formation correctly.", "Three micrographs: A two cells each with lined-up chromosomes, B one cell with one line of chromosomes, C one cell with sets moving apart.",
        "เมทาเฟส I มีคู่ฮอมอโลกัสเรียงกลางเซลล์เดียว เมทาเฟส II มีสองเซลล์และโครโมโซมเรียงเดี่ยว ซึ่งเป็นระยะที่โอโอไซต์ของคนหยุดรอสเปิร์ม",
        ("นับเซลล์", "ดูว่าเรียงเป็นคู่หรือเดี่ยว", "ตั้งชื่อระยะ"),
        "Picture C is read as anaphase from its separated rows; the micrograph is not sharp."),
    8: (3, "dna-halves-when-the-cell-splits", "ปริมาณ DNA ในวัฏจักรเซลล์", "การแบ่งเซลล์",
        "Order of DNA amount in a cell at four drawn stages of mitosis.", "Four drawings: chromosomes scattered, lined up, moving apart, and two cells being formed.",
        "ปริมาณ DNA ต่อเซลล์เพิ่มเป็นสองเท่าในระยะ S คงที่จนถึงแอนาเฟส และลดลงครึ่งหนึ่งเมื่อแบ่งไซโทพลาซึม",
        ("หาช่วงที่เส้นชันขึ้น", "หาช่วงที่เส้นคงที่", "หาจุดที่เส้นตก"),
        "In the last drawing the two cells are counted separately, as the paper intends."),
    9: (4, "fat-is-built-but-not-a-chain", "หน่วยย่อยของสารชีวโมเลกุล", "สารชีวโมเลกุล",
        "Which pairing of a biomolecule with its monomer is wrong.", "",
        "อะไมโลส โปรตีน และ RNA เป็นพอลิเมอร์ของกลูโคส กรดอะมิโน และนิวคลีโอไทด์ แต่ลิพิดไม่ใช่พอลิเมอร์",
        ("หาหน่วยที่ซ้ำกัน", "ดูว่าต่อเป็นสายหรือไม่", "บอกชื่อหน่วยย่อย"),
        "Fat is one glycerol with three fatty acids; many lipids hold no fatty acid at all."),
    10: (4, "long-chains-take-longer-to-digest", "เครื่องดื่มโปรตีนกับการย่อย", "สารชีวโมเลกุล",
        "How a drink of peptones and peptides compares with soy milk.", "",
        "เพปโทนและโปรตีนนมถั่วเหลืองย่อยแล้วได้กรดอะมิโนเหมือนกัน แต่โปรตีนสายยาวใช้เวลาย่อยนานกว่า",
        ("ดูชนิดของหน่วยย่อย", "ดูความยาวของสาย", "เทียบเวลาที่ใช้ย่อย"),
        "Peptides of two or three amino acids can enter gut cells whole; real soy milk also holds fat and sugar."),
    11: (4, "small-ones-pass-the-cellophane", "การแพร่ผ่านถุงเซลโลเฟน", "การลำเลียงสารผ่านเซลล์",
        "Test results inside and outside a cellophane bag of boiled starch and amino acid left in water.", "A tied cellophane bag of starch and amino acid in a beaker of distilled water, with a table of results.",
        "เซลโลเฟนยอมให้กรดอะมิโนผ่าน แต่ไม่ยอมให้แป้งผ่าน เพราะแป้งเป็นโมเลกุลขนาดใหญ่",
        ("เทียบขนาดโมเลกุล", "ดูว่าสารใดผ่านรูได้", "บอกว่าพบสารใดแต่ละด้าน"),
        "No printed row is right: free amino acids do not react with biuret reagent. Row ง is wrong in one box and row ค in two."),
    12: (5, "the-hair-cell-dries-first", "ขนรากในสารละลายเข้มข้น", "การลำเลียงสารผ่านเซลล์",
        "What happens to a root hair and the cell beside it after watering with 10% urea.", "A root hair (A) among soil particles, with the neighbouring cell (B); wall, nucleus and vacuole are labelled.",
        "ปุ๋ยยูเรียเข้มข้นทำให้น้ำออสโมซิสออกจากเซลล์ขนราก แวคิวโอลจึงเล็กลง แล้วน้ำจากเซลล์ข้างเคียงก็ออกตาม",
        ("เทียบความเข้มข้นในดินกับในเซลล์", "บอกทิศของน้ำ", "ดูว่าเซลล์ใดเสียน้ำก่อน"),
        "Urea also leaks slowly into cells, so real cells may recover part of their water."),
    13: (5, "one-x-hides-nothing", "ลักษณะด้อยบนโครโมโซม X", "พันธุศาสตร์",
        "Why recessive sex-linked traits are commoner in males.", "",
        "ชายมีโครโมโซม X แท่งเดียว แอลลีลด้อยบน X จึงแสดงออกเสมอ ส่วนหญิงต้องมีแอลลีลด้อยสองแอลลีล",
        ("นับโครโมโซม X", "ดูแอลลีลบนแต่ละแท่ง", "บอกว่าแสดงลักษณะหรือไม่"),
        "A few genes sit on both X and Y; the paper ignores them."),
    14: (6, "many-genes-make-a-smooth-hill", "พอลิยีนกับการกระจายของลักษณะ", "พันธุศาสตร์",
        "Which statement about polygenes is right.", "",
        "ลักษณะที่ควบคุมด้วยพอลิยีนแปรผันต่อเนื่อง ลดหลั่นตามจำนวนแอลลีลที่มีผล ส่วนยีนเดียวให้ลักษณะเพียงไม่กี่แบบ",
        ("นับจำนวนแบบ", "ดูว่าไล่ระดับหรือไม่", "ดูอัตราส่วน"),
        "Counts are made up to match the usual ratios; the blood-group bars are for many families."),
    15: (6, "one-b-for-him-two-for-her", "ลักษณะที่อยู่ใต้อิทธิพลของเพศ", "พันธุศาสตร์",
        "Baldness as a sex-influenced trait: which genotype statement is right.", "",
        "ในลักษณะที่อยู่ใต้อิทธิพลของเพศ ชาย Bb ศีรษะล้านแต่หญิง Bb ไม่ล้าน หญิงต้องมี BB จึงจะล้าน",
        ("ดูเพศ", "นับ B ที่ต้องใช้", "หาจีโนไทป์ที่เป็นไปได้"),
        "This one-gene rule is a school model; real hair loss depends on many genes and on age."),
    16: (6, "count-the-boxes-for-a-colour-blind-boy", "โอกาสมีลูกตาบอดสี", "พันธุศาสตร์",
        "Chance of a colour-blind son for a normal woman with a colour-blind father and a normal man.", "",
        "หญิงพาหะกับชายตาปกติมีโอกาส 1 ใน 4 ที่ลูกจะเป็นชายตาบอดสี หรือครึ่งหนึ่งของลูกชายทั้งหมด",
        ("เขียนแอลลีลบน X ของพ่อแม่", "จับคู่เซลล์สืบพันธุ์", "นับช่อง"),
        "The answer 25% counts all children; among sons alone it is 50% (ค)."),
    17: (6, "salty-blood-calls-for-adh", "ADH กับสมดุลน้ำ", "การรักษาดุลยภาพ",
        "How the body answers blood that is more concentrated than usual.", "",
        "เมื่อเลือดเข้มข้น ไฮโพทาลามัสทำให้กระหายน้ำและหลั่ง ADH มากขึ้น ไตจึงดูดน้ำกลับมากและปัสสาวะน้อย",
        ("อ่านความเข้มข้นของเลือด", "เทียบกับ ADH", "ดูปริมาณปัสสาวะ"),
        "Dials show direction only, not measured values."),
    18: (6, "find-the-first-broken-link-to-the-thyroid", "ผลของการขาด TSH", "ระบบต่อมไร้ท่อ",
        "What happens in a person who cannot make TSH.", "",
        "ถ้าไม่มี TSH ต่อมไทรอยด์ไม่ถูกกระตุ้นจึงแทบไม่สร้างไทรอกซิน TRH สูงขึ้น และต่อมไทรอยด์เล็กลงไม่ใช่โตขึ้น",
        ("ไล่จากไฮโพทาลามัส", "หาจุดที่ขาด", "บอกผลต่อต่อมไทรอยด์"),
        "A thyroid without TSH still makes a trace of thyroxine; the plate shows none."),
    19: (7, "name-the-hormone-then-its-gland", "แหล่งสร้างและหน้าที่ของฮอร์โมน", "ระบบต่อมไร้ท่อ",
        "Which row pairs a hormone wrongly with its source or job.", "",
        "เมลาโทนินสร้างจากต่อมไพเนียลและเกี่ยวกับการนอน ฮอร์โมนที่กระตุ้นการสร้างเมลานินคือ MSH",
        ("ดูผลที่เกิด", "บอกชื่อฮอร์โมน", "จับคู่กับต่อม"),
        "Row ก says calcitonin lowers calcium uptake in the gut; that effect is small, its main work is on bone."),
    20: (7, "two-messages-from-the-back-lobe", "อวัยวะเป้าหมายของฮอร์โมนต่อมใต้สมอง", "ระบบต่อมไร้ท่อ",
        "Target organs of the two hormones released by neurosecretory cells in the back of the pituitary.", "Hypothalamus with neurosecretory cells whose ends release two hormones, A and B, into blood in the back lobe.",
        "ต่อมใต้สมองส่วนหลังปล่อย ADH ไปยังไต และออกซิโทซินไปยังเต้านมกับมดลูก",
        ("แยกส่วนหน้ากับส่วนหลัง", "ตามลูกศร", "จับคู่ฮอร์โมนกับอวัยวะ"),
        "Hormones travel in the blood to the whole body; arrows show only the organs that answer."),
    21: (8, "sucking-calls-oxytocin-to-the-breast", "การหลั่งน้ำนมเมื่อทารกดูดนม", "ระบบต่อมไร้ท่อ",
        "Which substances A, B and C carry the message in the milk let-down diagram.", "Flow chart: sucking, A, hypothalamus, B, pituitary, C, mammary gland, milk flows.",
        "การดูดนมส่งกระแสประสาทไปไฮโพทาลามัส ซึ่งสร้างออกซิโทซิน ส่งลงต่อมใต้สมองส่วนหลังและปล่อยสู่เลือดไปบีบน้ำนม",
        ("ตามเส้นประสาทขาเข้า", "ตามใยประสาทลงต่อมใต้สมอง", "ตามเลือดไปเต้านม"),
        "Prolactin makes the milk; oxytocin squeezes it out, which is what the diagram shows."),
    22: (8, "an-inner-frame-without-a-backbone", "โครงร่างค้ำจุนของสัตว์", "การเคลื่อนที่ของสิ่งมีชีวิต",
        "Which claim about animal skeletons is wrong.", "",
        "เอโคโนเดิร์มเช่นดาวทะเลมีโครงร่างแข็งภายใน แม้ไม่มีกระดูกสันหลัง แมลงมีโครงร่างภายนอก และไส้เดือนดินใช้ของเหลวค้ำจุน",
        ("หาส่วนแข็ง", "ดูว่าอยู่ข้างในหรือข้างนอก", "ดูว่ามีกระดูกสันหลังหรือไม่"),
        "The sea star's plates are drawn larger and fewer than life."),
    23: (8, "the-short-balloon-pulls", "ไบเซพและไตรเซพ", "การเคลื่อนที่ของสิ่งมีชีวิต",
        "Which statement about biceps and triceps in bending or straightening the arm is right.", "",
        "ขณะงอแขนไบเซพหดตัวและไตรเซพคลายตัว ขณะเหยียดแขนสลับกัน",
        ("ดูท่าแขน", "หากล้ามเนื้อที่สั้น", "ตรวจว่าเข้ากันหรือไม่"),
        "A straight arm hanging down needs little triceps force; the model shows active straightening."),
    24: (9, "stripes-nuclei-and-branches", "กล้ามเนื้อสามชนิด", "การเคลื่อนที่ของสิ่งมีชีวิต",
        "Which row of properties of the three kinds of muscle cell is wrong.", "",
        "กล้ามเนื้อโครงร่างมีลาย หลายนิวเคลียส และอยู่ในอำนาจจิตใจ กล้ามเนื้อเรียบไม่มีลายและอยู่นอกอำนาจจิตใจ กล้ามเนื้อหัวใจมีลายและแตกแขนง",
        ("ดูลาย", "นับนิวเคลียส", "ดูการแตกแขนง"),
        "Some heart muscle cells hold two nuclei."),
    25: (9, "the-sweet-potato-is-a-root", "ลำต้นที่เปลี่ยนไปทำหน้าที่พิเศษ", "โครงสร้างของพืชดอก",
        "Which plant has no stem changed for a special job.", "",
        "ผักกระเฉดมีลำต้นหุ้มนวมช่วยลอยน้ำ เฟื่องฟ้ามีหนาม พวงชมพูมีมือเกาะ ซึ่งเปลี่ยนมาจากลำต้น แต่หัวมันเทศเป็นรากสะสมอาหาร",
        ("หาข้อและใบ", "ดูตำแหน่งที่งอก", "แยกรากกับลำต้น"),
        "The tendril of coral vine grows from the tip of its flower stalk, which counts as stem."),
    26: (9, "from-thin-walls-to-stone", "ความหนาของผนังเซลล์พืช", "โครงสร้างของพืชดอก",
        "Which list runs from the thinnest cell wall to the thickest.", "",
        "คลอเรงคิมามีผนังบางที่สุด คอร์กหนาขึ้นเล็กน้อย ไฟเบอร์มีผนังหนา และสเกลอรีดหรือเซลล์หินหนาที่สุด",
        ("ดูช่องกลางเซลล์", "เทียบกับผนัง", "เรียงลำดับ"),
        "Wall shares are typical teaching values, not measurements; fibres and sclereids overlap in nature."),
    27: (9, "side-roots-start-at-the-core", "จุดกำเนิดของราก", "โครงสร้างของพืชดอก",
        "Which claim is right for a root that starts from the pericycle.", "",
        "รากแขนงเกิดจากเพริไซเคิลของรากแก้วซึ่งเจริญจากแรดิเคิล ส่วนรากค้ำจุนและรากฝอยแตกจากลำต้น",
        ("หาจุดที่งอก", "ดูว่าเป็นรากหรือลำต้น", "ตั้งชื่อราก"),
        "Fibrous and prop roots also bear side roots from their own pericycle."),
    28: (9, "plus-zero-or-minus-pores", "ระดับของปากใบ", "โครงสร้างของพืชดอก",
        "Marking the height of stomata as -, 0 or + for four plants.", "",
        "พืชชายเลนและพืชทะเลทรายมีปากใบจมต่ำกว่าผิวเพื่อลดการเสียน้ำ พืชทั่วไปมีปากใบเสมอผิว พืชที่ชื้นมากมีปากใบยกสูง",
        ("หาเซลล์คุม", "เทียบกับผิวใบ", "ใส่เครื่องหมาย"),
        "How deep the pores lie varies between mangrove species; the paper uses the general rule."),
    29: (10, "sugar-pulls-water-into-the-urine", "ผลของน้ำตาลในเลือดสูง", "ระบบขับถ่าย",
        "Which statements about high blood sugar in type 2 diabetes are right.", "",
        "เบาหวานชนิดที่ 2 เกิดจากเซลล์ตอบสนองต่ออินซูลินน้อยลง น้ำตาลในท่อไตดึงน้ำไว้จึงปัสสาวะบ่อยและกระหายน้ำ และมักพบความดันเลือดสูงร่วมด้วย",
        ("ตามน้ำตาลไปที่ไต", "ตามการเสียน้ำ", "ดูผลต่อหลอดเลือด"),
        "High blood pressure often goes with type 2 diabetes but has other causes too."),
    30: (10, "adh-opens-the-last-duct", "หน้าที่ของส่วนต่าง ๆ ในหน่วยไต", "ระบบขับถ่าย",
        "Which claim about a numbered nephron is right.", "A nephron with its vessels, parts numbered 1 to 9; 7 is the collecting duct and 8 the thick rising limb.",
        "ท่อรวมเป็นเป้าหมายของ ADH ห่วงเฮนเลขาขึ้นปั๊มเกลือแต่น้ำผ่านไม่ได้ ท่อขดส่วนต้นดูดกลูโคสกลับ และโกลเมอรูลัสกรองเลือด",
        ("หาจุดที่กรอง", "ตามท่อไปเรื่อย ๆ", "บอกหน้าที่แต่ละช่วง"),
        "ADH also acts on the last part of the second coiled tubule."),
    31: (10, "from-leaf-needles-to-a-kidney-stone", "ออกซาเลตกับนิ่วในไต", "ระบบขับถ่าย",
        "Which substance in some vegetables makes kidney stones more likely.", "",
        "ผักบางชนิดมีออกซาเลตมาก ออกซาเลตที่ดูดซึมจะจับแคลเซียมในไตเป็นผลึกแคลเซียมออกซาเลต ซึ่งรวมเป็นนิ่วได้",
        ("หาแหล่งออกซาเลต", "ตามการดูดซึม", "หาที่ที่ผลึกรวมกัน"),
        "Crystals and the stone are drawn far larger than life."),
    32: (11, "flame-coil-thread-or-gill", "อวัยวะรักษาสมดุลของสัตว์", "ระบบขับถ่าย",
        "Which pair of animal and balance organ is wrong.", "",
        "พลานาเรียใช้เฟลมเซลล์ ไส้เดือนดินใช้เนฟริเดียม แมลงใช้ท่อมัลพิเกียน และปลาทะเลขับเกลือทางเหงือก",
        ("ดูรูปร่างอวัยวะ", "ดูว่าต่อกับอะไร", "จับคู่กับสัตว์"),
        "A bird's cloaca is counted because it takes back water before the droppings leave."),
    33: (11, "one-axon-the-rest-are-dendrites", "แอกซอนและเดนไดรต์", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "How many axons and dendrites a neuron with ten processes has.", "",
        "เซลล์ประสาทมีแอกซอนหนึ่งแขนง ส่วนแขนงที่เหลือเป็นเดนไดรต์ จำนวนเดนไดรต์ใช้แบ่งชนิดเซลล์ประสาท",
        ("หาแอกซอน", "นับเดนไดรต์", "บอกชนิด"),
        "A few neurons have no true axon; the paper ignores them."),
    34: (11, "sodium-in-first-then-potassium-out", "ช่องไอออนระหว่างแอกชันโพเทนเชียล", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Order of the events in an action potential.", "",
        "ช่อง Na+ เปิดก่อนจึงเกิดดีโพลาไรเซชัน แล้วช่อง Na+ ถูกอุดและช่อง K+ เปิดจึงเกิดรีโพลาไรเซชัน",
        ("ดูช่อง Na+", "ดูช่อง K+", "อ่านศักย์ไฟฟ้า"),
        "Leak channels and the sodium-potassium pump are left out."),
    35: (11, "sodium-sets-the-peak", "ผลของสารต่อช่องไอออน", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "A substance lowers the action potential and deepens the hyperpolarisation: what does it do.", "",
        "การปิดช่อง Na+ ทำให้ยอดของแอกชันโพเทนเชียลต่ำลง การปิดช่อง K+ ทำให้ช่วงขาลงช้า และการเปิดช่อง K+ มากทำให้ศักย์ลงลึกกว่าเดิม",
        ("เทียบความสูงของยอด", "เทียบช่วงขาลง", "เทียบจุดต่ำสุด"),
        "Closing sodium channels explains the lower peak; the deeper dip in the paper fits because less sodium leaks in against potassium."),
    36: (11, "fight-or-flight-opens-the-pupil", "ผลของระบบประสาทซิมพาเทติก", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Which effect does not come from a drug that stimulates the sympathetic system.", "",
        "ระบบซิมพาเทติกทำให้เหงื่อออก หัวใจเต้นเร็ว ความดันเลือดสูง และรูม่านตาขยาย ส่วนรูม่านตาหรี่เป็นผลของพาราซิมพาเทติก",
        ("เทียบก่อนกับหลัง", "บอกว่าเพิ่มหรือลด", "แยกสองระบบ"),
        "Pressures are examples. Light also narrows the pupil."),
    37: (11, "the-last-neuron-touches-the-muscle", "เซลล์ประสาทของระบบอัตโนวัติ", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Which neurons make the smooth muscle of arteries contract.", "",
        "เซลล์ประสาทซิมพาเทติกหลังปมประสาทเป็นตัวสั่งกล้ามเนื้อเรียบของหลอดเลือดแดง เซลล์ก่อนปมเพียงส่งต่อให้ในปมประสาท",
        ("แยกสองระบบ", "หาปมประสาท", "ดูว่าเซลล์ใดแตะอวัยวะ"),
        "Most arteries have no parasympathetic supply."),
    38: (12, "where-fibres-leave-nothing-is-seen", "จุดบอดและส่วนอื่นของตา", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Where the optic nerve leaves the retina.", "",
        "เส้นประสาทตาออกจากจอตาที่จุดบอด ซึ่งไม่มีเซลล์รับแสงจึงไม่เกิดภาพ",
        ("หาเส้นประสาทตา", "หาจุดที่ออกจากลูกตา", "เทียบกับโฟเวีย"),
        "Layers of the eye wall are drawn thicker than life."),
    39: (12, "the-bodys-own-painkiller", "สารที่ลดความเจ็บปวด", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Which substance the body makes to lessen pain.", "",
        "ร่างกายสร้างเอนดอร์ฟินเพื่อลดความเจ็บปวด มอร์ฟีนจับตัวรับเดียวกันแต่เป็นยาจากฝิ่น",
        ("ดูแหล่งที่มา", "ดูตัวรับ", "ดูผล"),
        "Molecule shapes are symbols, not true structures."),
    40: (12, "every-taste-all-over-the-tongue", "การรับรสบนลิ้น", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Which claim about taste on the tongue is right.", "",
        "ตุ่มรับรสทุกรสกระจายอยู่ทั่วลิ้น แผนที่ลิ้นที่แบ่งเขตรสเป็นความเข้าใจผิด",
        ("ดูสีของจุด", "ดูว่ากระจายหรือแบ่งเขต", "ดูบริเวณที่ไม่รับรส"),
        "Each real bud senses all five tastes; the plate colours one taste per dot. The middle of the tongue has few buds."),
    41: (12, "monera-have-no-nucleus", "ลักษณะของมอเนอรา", "ความหลากหลายของสิ่งมีชีวิต",
        "Which claim about the kingdom Monera is wrong.", "",
        "สิ่งมีชีวิตในอาณาจักรมอเนอราเป็นโพรคาริโอต ไม่มีเยื่อหุ้มนิวเคลียส บางชนิดไม่มีผนังเซลล์",
        ("หาเยื่อหุ้มนิวเคลียส", "ดูผนังเซลล์", "ดูเยื่อสีเขียว"),
        "Cells are not drawn to one scale; the yeast is many times larger than the bacteria."),
    42: (12, "one-lives-free-three-need-a-host", "โพรทิสต์ที่ดำรงชีวิตอิสระ", "ความหลากหลายของสิ่งมีชีวิต",
        "Which protist can live on its own.", "",
        "คลอเรลลาสังเคราะห์ด้วยแสงและอยู่อิสระในน้ำ ส่วนพลาสโมเดียม ทริพาโนโซมา และไกอาร์เดียเป็นปรสิต",
        ("ดูที่อยู่", "ดูว่ามีคลอโรพลาสต์หรือไม่", "แยกปรสิตออก"),
        "Panels are not drawn to one scale."),
    43: (12, "only-chytrid-spores-swim", "สปอร์ของราแต่ละไฟลัม", "ความหลากหลายของสิ่งมีชีวิต",
        "Which phylum of fungi has reproductive cells that move.", "",
        "ราในไฟลัมไคทริดิโอไมโคตามีเซลล์สืบพันธุ์และสปอร์ที่มีแฟลเจลลัมจึงว่ายน้ำได้ ราไฟลัมอื่นไม่มี",
        ("หาแฟลเจลลัม", "ดูที่เกิดสปอร์", "นับสปอร์"),
        "The chytrid's spores stand in for its gametes, which also have one tail."),
    44: (13, "naked-seeds-on-a-scale", "ลักษณะของพืชเมล็ดเปลือย", "ความหลากหลายของสิ่งมีชีวิต",
        "Which claims about gymnosperms are wrong.", "",
        "พืชเมล็ดเปลือยมีราก ลำต้น และใบที่แท้จริง ออวุลมีผนังหุ้มแต่ไม่มีรังไข่ และไม่สร้างซอรัส",
        ("หาเมล็ด", "ดูว่ามีผลหรือไม่", "แยกซอรัสของเฟิร์น"),
        "An ovule's coat (integument) becomes the seed coat, so naked seeds still have one."),
    45: (13, "answer-yes-or-no-down-the-key", "ไดโคโตมัสคีย์ของพืช", "ความหลากหลายของสิ่งมีชีวิต",
        "Which groups of a printed plant key have seeds.", "Printed as text: a four-step key with groups A to E.",
        "ไดโคโตมัสคีย์แยกสิ่งมีชีวิตด้วยคำถามที่มีสองคำตอบ พืชที่มีท่อลำเลียงครบทุกส่วนและมีโคนหรือดอกเป็นพืชมีเมล็ด",
        ("ตอบเรื่องท่อลำเลียง", "ตอบเรื่องรากและใบ", "ตอบเรื่องโคน"),
        "Ferns and club mosses, which also have pipes throughout, are missing from the paper's key."),
    46: (13, "muscle-on-one-side-only", "โพรงลำตัวของสัตว์", "ความหลากหลายของสิ่งมีชีวิต",
        "Which phylum has a pseudocoelom.", "",
        "โพรงลำตัวเทียมมีเนื้อเยื่อชั้นกลางบุเฉพาะด้านผนังลำตัว พบในหนอนตัวกลม ส่วนโพรงที่แท้จริงมีเนื้อเยื่อชั้นกลางบุรอบ",
        ("หาเนื้อเยื่อชั้นกลาง", "หาโพรง", "ดูว่าบุรอบหรือไม่"),
        "The muscle layer stands for all tissue from the middle layer."),
    47: (13, "rings-spines-or-stings", "ไฟลัมของสัตว์", "ความหลากหลายของสิ่งมีชีวิต",
        "Which pair of phylum and animal is right.", "",
        "แมงกะพรุนและซีแอนีโมนีอยู่ในไฟลัมไนดาเรีย ไส้เดือนทะเลเป็นแอนเนลิดา ไส้เดือนฝอยเป็นนีมาโทดา เม่นทะเลเป็นเอไคโนเดอร์มาตา",
        ("ดูปล้อง", "ดูสมมาตร", "จับคู่ไฟลัม"),
        "The roundworm is drawn far larger than the others."),
    48: (13, "the-sea-star-is-our-kin", "สายวิวัฒนาการของสัตว์", "ความหลากหลายของสิ่งมีชีวิต",
        "Which phylum is close kin of backboned animals.", "",
        "เอไคโนเดิร์มและสัตว์มีกระดูกสันหลังเป็นดิวเทอโรสโตม บลาสโทพอร์เจริญเป็นทวารหนัก จึงเป็นญาติใกล้ชิดกัน",
        ("หาสัตว์มีกระดูกสันหลัง", "ลากลงถึงจุดร่วม", "ดูว่าใครใช้จุดร่วมนั้น"),
        "Lengths of the branches do not show time."),
    49: (14, "the-thin-ring-that-thickens", "การเติบโตของกิ่งไม้", "โครงสร้างของพืชดอก",
        "Which claim about growth of flowering plants is right.", "",
        "การเติบโตทุติยภูมิเกิดจากการแบ่งเซลล์ของแคมเบียมท่อลำเลียงและแคมเบียมคอร์ก ส่วนปลายยอดทำให้ยาวขึ้น",
        ("หาปลายยอด", "หาชั้นแบ่งเซลล์ด้านข้าง", "บอกสิ่งที่แต่ละชั้นสร้าง"),
        "ก is arguable: secondary xylem is wood by definition, but soft-stemmed plants make too little to call it that. Layers are drawn much thicker than life."),
    50: (14, "scattered-in-the-stem-ringed-in-the-root", "ท่อลำเลียงในลำต้นและราก", "โครงสร้างของพืชดอก",
        "Which claim about the build of flowering plants is wrong.", "",
        "ลำต้นใบเลี้ยงเดี่ยวมีมัดท่อลำเลียงกระจาย แต่รากใบเลี้ยงเดี่ยวมีท่อลำเลียงเรียงเป็นวงรอบพิธ",
        ("แยกรากกับลำต้น", "ดูการเรียงของท่อ", "บอกจำนวนใบเลี้ยง"),
        "Young organs, before any thickening."),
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
        key = f"biology.posn2561_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2561",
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
