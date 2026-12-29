"""Idempotently write the POSN 2568 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2568.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-68-biology.pdf"
SHA256 = "f95226a8c12e7565"
SHEET = "posn2568_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (2, "reporting-results-as-found", "การรายงานผลการทดลองตามจริง", "กระบวนการทางวิทยาศาสตร์",
        "Which practice is acceptable under bioethics.", "",
        "นักวิจัยต้องรายงานผลตามที่พบ แม้ไม่สอดคล้องกับสมมติฐาน การตัด แก้ หรือสร้างข้อมูลถือว่าผิดจริยธรรม",
        ("เทียบรายงานกับบันทึกผลจริงทีละค่า", "ดูว่ามีค่าหาย ค่าเปลี่ยน หรือค่าเกินมาหรือไม่"),
        "Recast on four original reports of one notebook."),
    2: (2, "one-variable-and-a-control", "ตัวแปรและชุดควบคุมในการทดลอง", "กระบวนการทางวิทยาศาสตร์",
        "Which statement about variables, question and hypothesis fits an experiment giving white blood cells IL-2 at four strengths.", "Table of cell numbers after 48 hours at 0, 20, 100 and 500 IU/mL of IL-2.",
        "การทดลองที่สรุปผลได้ต้องเปลี่ยนตัวแปรต้นเพียงอย่างเดียว ควบคุมตัวแปรอื่นให้เท่ากัน และมีชุดควบคุมไว้เปรียบเทียบ",
        ("หาตัวแปรที่ผู้ทดลองตั้งใจเปลี่ยน", "ตรวจว่าตัวแปรอื่นเท่ากันทุกชุด", "หาชุดที่ไม่ได้รับตัวแปรต้น"),
        "Recast on four original pairs of wells."),
    3: (2, "steps-of-engineering-design", "ขั้นตอนการออกแบบเชิงวิศวกรรม", "กระบวนการทางวิทยาศาสตร์",
        "Which step of engineering design is comparing dry weights of black soldier fly larvae and left-over feed for three feeds.", "",
        "กระบวนการออกแบบเชิงวิศวกรรมเริ่มจากระบุปัญหา รวบรวมข้อมูล ออกแบบวิธี ลงมือทำ ทดสอบและประเมินผล แล้วจึงนำเสนอ",
        ("ดูว่ามีผลการวัดแล้วหรือยัง", "การเปรียบเทียบผลที่วัดได้คือขั้นทดสอบและประเมินผล"),
        "Recast on four original scenes."),
    4: (2, "lipid-structures-and-properties", "โครงสร้างของลิพิดชนิดต่าง ๆ", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which statement fits a plant lipid rich in unsaturated fatty acids with a sterol like cholesterol.", "",
        "กรดไขมันไม่อิ่มตัวมีพันธะคู่ จึงหลอมเหลวที่อุณหภูมิต่ำและถูกออกซิไดซ์ง่าย ฟอสโฟลิพิดและสเตอรอลเป็นส่วนประกอบของเยื่อหุ้มเซลล์",
        ("นับพันธะคู่ในกรดไขมัน", "ดูว่ามีหมู่ฟอสเฟตหรือวงแหวนสี่วงหรือไม่"),
        "Recast on four original structures. Plant sterols are not used directly to make human sex hormones."),
    5: (2, "reducing-sugars-and-benedict", "น้ำตาลรีดิวซ์กับสารละลายเบเนดิกต์", "สารอินทรีย์ในสิ่งมีชีวิต",
        "What follows when two of four carbohydrates turn Benedict's solution brick red.", "",
        "สารละลายเบเนดิกต์ให้ตะกอนสีแดงอิฐกับน้ำตาลที่มีหมู่แอลดีไฮด์หรือคีโตนอิสระ ซูโครสไม่มีหมู่นี้ จึงไม่ให้ผล",
        ("หาปลายที่เปิดได้", "เทียบจำนวนปลายกับจำนวนหน่วยน้ำตาล"),
        "Recast on four drawn sugars."),
    6: (3, "side-chains-and-protein-properties", "หมู่ข้างของกรดแอมิโนกับสมบัติของโปรตีน", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Properties of a protein rich in glutamic acid, tyrosine and lysine but with no cysteine.", "Structures of glutamic acid, tyrosine, lysine and cysteine.",
        "หมู่ข้างกำหนดสมบัติของโปรตีน วงแหวนของไทโรซีนดูดกลืนแสงที่ 280 nm ซิสเทอีนสร้างพันธะไดซัลไฟด์ กลูตาเมตมีประจุลบ และไลซีนมีประจุบวก",
        ("แยกหมู่ข้างออกจากส่วนที่เหมือนกัน", "มองหาวงแหวน กำมะถัน และประจุ"),
        "Structures redrawn as they are at pH 7."),
    7: (3, "elements-of-organic-compounds", "ธาตุองค์ประกอบของสารอินทรีย์", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which statement about the elements in proteins, lipids, carbohydrates and nucleic acids is right.", "",
        "คาร์โบไฮเดรตและไตรกลีเซอไรด์มี C, H, O โปรตีนมี N เสมอและมักมี S กรดนิวคลีอิกมี N และ P แต่ไม่มี S",
        ("ดูว่ามี N, P และ S หรือไม่", "ถ้ามีเพียง C, H, O ให้เทียบสัดส่วนของ O กับ C"),
        "Shares worked out from starch, tristearin, serum albumin and the four DNA nucleotides."),
    8: (3, "hydrogen-bonds-in-water", "พันธะและขั้วของโมเลกุลน้ำ", "น้ำและสารอนินทรีย์",
        "Which statement about water is right.", "",
        "ออกซิเจนในน้ำดึงอิเล็กตรอนแรงกว่าไฮโดรเจน โมเลกุลจึงมีขั้วและยึดกันด้วยพันธะไฮโดรเจน การสลายพันธะนี้ใช้ความร้อนมาก น้ำจึงมีความจุความร้อนจำเพาะสูง",
        ("แยกพันธะภายในโมเลกุลกับระหว่างโมเลกุล", "ออกซิเจนมีขั้ว δ− ไฮโดรเจนมีขั้ว δ+"),
        "Recast on one drawn group of water molecules."),
    9: (3, "enzymes-and-activation-energy", "เอนไซม์กับพลังงานกระตุ้น", "เอนไซม์",
        "Which statement about enzymes is right.", "",
        "เอนไซม์ลดพลังงานกระตุ้น ทำให้ปฏิกิริยาเกิดเร็วขึ้น แต่ไม่เปลี่ยนพลังงานของสารตั้งต้นและผลิตภัณฑ์",
        ("หาระดับของสารตั้งต้น ยอดกราฟ และผลิตภัณฑ์", "พลังงานกระตุ้นคือระยะจากสารตั้งต้นถึงยอด"),
        "Recast on an original energy graph."),
    10: (3, "facilitated-diffusion-of-glucose", "การแพร่แบบฟาซิลิเทตของกลูโคส", "การลำเลียงสารผ่านเซลล์",
        "Glucose entering two like cells by facilitated diffusion when one of them cannot make ATP.", "",
        "การแพร่แบบฟาซิลิเทตใช้โปรตีนตัวพาแต่ไม่ใช้ ATP อัตราขึ้นกับความต่างของความเข้มข้นและจำนวนตัวพา จึงมีค่าสูงสุดเมื่อตัวพาถูกใช้หมด",
        ("ถามว่าการลำเลียงนี้ใช้ ATP หรือไม่", "อัตราสูงสุดบอกจำนวนตัวพา สารแย่งจับทำให้ต้องใช้กลูโคสมากขึ้น"),
        "Recast on original uptake curves. True at the start only: a cell with ATP soon traps glucose as glucose 6-phosphate."),
    11: (3, "kinds-of-vesicle-transport", "เอนโดไซโทซิสและเอกโซไซโทซิส", "การลำเลียงสารผ่านเซลล์",
        "Which statement compares receptor-mediated endocytosis with pinocytosis correctly.", "",
        "ฟาโกไซโทซิสนำอนุภาคใหญ่เข้า พิโนไซโทซิสนำของเหลวเข้าโดยไม่จำเพาะ การนำเข้าโดยอาศัยตัวรับจำเพาะต่อสารที่จับตัวรับ ทุกแบบใช้พลังงาน",
        ("ดูว่าสารเข้าหรือออก", "ดูขนาดของสารและตัวรับบนเยื่อหุ้ม"),
        "Recast on four original drawings."),
    12: (4, "poisons-of-the-mitochondrion", "สารยับยั้งการทำงานของไมโทคอนเดรีย", "การหายใจระดับเซลล์",
        "What happens in respiration when ATP synthase is blocked, as by oligomycin.", "",
        "ปิด ATP synthase ทำให้โปรตอนสะสมและการใช้ออกซิเจนช้าลง สารที่ทำให้โปรตอนรั่วทำให้ใช้ออกซิเจนเร็วขึ้นแต่ไม่ได้ ATP ไซยาไนด์หยุดทั้งสามอย่าง",
        ("ดูว่าออกซิเจนยังถูกใช้หรือไม่", "ดูว่าความต่างของโปรตอนสูงขึ้นหรือลดลง"),
        "Recast on original bar charts; the values are illustrative."),
    13: (4, "atp-from-each-stage", "ขั้นตอนที่สร้าง ATP จากกลูโคส", "การหายใจระดับเซลล์",
        "How a cell makes ATP when it breaks glucose down by fermentation.", "",
        "ในการหมัก เซลล์ได้ ATP จากไกลโคลิซิสเพียง 2 โมเลกุลต่อกลูโคส ขั้นที่เหลือมีหน้าที่คืน NAD⁺ การถ่ายทอดอิเล็กตรอนให้ ATP มากที่สุดแต่ต้องใช้ออกซิเจน",
        ("ดูว่ามีออกซิเจนหรือไม่", "ถ้าไม่มี เหลือเพียงไกลโคลิซิสในไซโทซอล"),
        "Recast on one original plate; 28 ATP from the electron chain is the usual estimate."),
    14: (4, "changing-objective-lenses", "กำลังขยายของเลนส์ใกล้วัตถุ", "กล้องจุลทรรศน์",
        "How the image changes on going from a 40x objective to a 100x one with immersion oil, with a 10x eyepiece.", "",
        "กำลังขยายรวมเท่ากับเลนส์ใกล้วัตถุคูณเลนส์ใกล้ตา เลนส์กำลังสูงมี NA มาก จึงเห็นรายละเอียดดีขึ้น แต่ภาพแคบและมืดลง",
        ("หารกำลังขยายใหม่ด้วยกำลังขยายเดิม", "เทียบ NA เพื่อดูความละเอียด"),
        "Recast on four drawn objectives with usual numerical apertures."),
    15: (4, "prokaryote-or-eukaryote", "เซลล์โพรแคริโอตและยูแคริโอต", "โครงสร้างของเซลล์",
        "Two cells under the electron microscope: one with ER and mitochondria, one with only ribosomes and genetic material in its cytoplasm.", "",
        "เซลล์ยูแคริโอตมีนิวเคลียสและออร์แกเนลล์ที่มีเยื่อหุ้ม เซลล์โพรแคริโอตมีสารพันธุกรรมและไรโบโซมอยู่ในไซโทพลาซึมโดยไม่มีเยื่อหุ้ม",
        ("มองหาออร์แกเนลล์ที่มีเยื่อหุ้ม", "ดูผนังเซลล์และคลอโรพลาสต์เพื่อแยกกลุ่มยูแคริโอต"),
        "Recast on four original cell plans."),
    16: (4, "organelles-fit-the-job", "ออร์แกเนลล์กับหน้าที่ของเซลล์", "โครงสร้างของเซลล์",
        "Which organelles are plentiful in stomach-lining cells that secrete much enzyme.", "",
        "เซลล์ที่หลั่งโปรตีนมี RER และกอลจิมาก เซลล์ที่สร้างสเตอรอยด์มี SER มาก เซลล์ที่ใช้พลังงานมากมีไมโทคอนเดรียมาก เซลล์ที่กินสิ่งแปลกปลอมมีไลโซโซมมาก",
        ("หาออร์แกเนลล์ที่มีมากที่สุด", "โยงหน้าที่ของออร์แกเนลล์กับงานของเซลล์"),
        "Recast on four original cells."),
    17: (4, "chromosome-lineups-in-meiosis", "การเรียงตัวของโครโมโซมในไมโอซิส", "การแบ่งเซลล์",
        "The stage of a meiotic cell whose chromosomes lie in pairs at the middle with chiasmata.", "",
        "เมทาเฟส I มีโครโมโซมเรียงเป็นคู่กลางเซลล์ เมทาเฟส II และไมโทซิสเรียงเดี่ยว แต่เซลล์ในเมทาเฟส II มีโครโมโซมเพียงครึ่งหนึ่ง",
        ("ดูว่าโครโมโซมเข้าคู่กันหรือไม่", "ดูตำแหน่งและนับจำนวนแท่งต่อเซลล์"),
        "Recast on four original drawings of a 2n = 4 cell."),
    18: (4, "plant-cells-fit-their-jobs", "โครงสร้างของเซลล์พืชกับหน้าที่", "เนื้อเยื่อพืช",
        "Which statement about fibres, sieve tubes, stomata and companion cells is right.", "",
        "เส้นใยมีผนังหนาและตายเมื่อโตเต็มที่ เซลล์หลอดตะแกรงมีชีวิตแต่ไม่มีนิวเคลียส เซลล์ประกบมีไมโทคอนเดรียมาก เซลล์คุมมีคลอโรพลาสต์",
        ("ดูผนังเซลล์และนิวเคลียส", "ดูว่ามีไมโทคอนเดรียหรือคลอโรพลาสต์มากหรือไม่"),
        "Recast on four original cells. Option ค is loosely worded: the guard cells hold chloroplasts, not the pore."),
    19: (4, "chromosome-sets-in-a-flower", "จำนวนชุดโครโมโซมในพืชดอก", "การสืบพันธุ์ของพืชดอก",
        "Endosperm in metaphase holds 30 chromosomes; which statement about other cells of the plant is wrong.", "",
        "เอนโดสเปิร์มเป็น 3n เซลล์ร่างกายและเซลล์แม่สปอร์เป็น 2n ส่วนสปอร์เป็น n ในโพรเฟส I จำนวนไบวาเลนต์เท่ากับ n",
        ("หา n จากเอนโดสเปิร์มโดยหารด้วย 3", "คูณกลับตามจำนวนชุดของเซลล์ที่ถาม"),
        "Recast on four original cells of a 2n = 10 plant."),
    20: (5, "base-shares-and-strands", "สัดส่วนเบสของกรดนิวคลีอิก", "สารพันธุกรรม",
        "What kind of nucleic acid holds A 27%, G 23%, C 27% and T 23%.", "",
        "ไทมีนพบใน DNA ยูราซิลพบใน RNA กรดนิวคลีอิกสายคู่มี A เท่ากับ T หรือ U และ G เท่ากับ C",
        ("ดูว่ามี T หรือ U", "เทียบ A กับคู่ของมัน และ G กับ C"),
        "One panel shows the paper's own figures."),
    21: (5, "chromatids-in-dividing-plant-cells", "โครมาทิดในระยะแบ่งเซลล์ของพืช", "การแบ่งเซลล์",
        "Which statement about chromatids, DNA and ploidy fits four photographed onion cells, two from a root tip and two microsporocytes.", "Photographs: late anaphase and metaphase of mitosis, metaphase I, and metaphase II in a dyad.",
        "โครโมโซมมีสองโครมาทิดจนถึงเมทาเฟส และมีหนึ่งโครมาทิดหลังแยกในแอนาเฟสของไมโทซิสหรือแอนาเฟส II ส่วนแอนาเฟส I แยกเฉพาะฮอมอโลกัสโครโมโซม",
        ("ดูว่าซิสเตอร์โครมาทิดแยกจากกันแล้วหรือยัง", "นับโมเลกุลดีเอ็นเอในเยื่อหุ้มเซลล์เดียวกัน"),
        "Recast on four original drawings of a 2n = 4 plant."),
    22: (5, "codon-and-anticodon-directions", "โคดอนกับแอนติโคดอน", "การสังเคราะห์โปรตีน",
        "Which statement about a tRNA with anticodon 3'-UAC-5' is wrong.", "",
        "codon กับ anticodon จับกันแบบสวนทิศ แอนติโคดอน 3′-UAC-5′ จับกับ codon 5′-AUG-3′ ซึ่งถอดรหัสจากดีเอ็นเอแม่แบบ 3′-TAC-5′",
        ("เขียน codon จากปลาย 5′ ไป 3′", "จับคู่เบสกับแอนติโคดอนจากปลาย 3′ ไป 5′"),
        "Option ค is also doubtful: 5'-ATG-3' is the coding strand, not the template. ก is recorded as the plain error."),
    23: (5, "hair-and-blood-group-of-children", "เส้นผมและหมู่เลือดของลูก", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Which statement about a family's wavy hair (incomplete dominance) and ABO groups is wrong.", "",
        "หาฟีโนไทป์ของลูกทีละลักษณะแล้วคูณกัน พ่อแม่ Hh IᴮIᴮ กับ hh Iᴬi มีลูกได้ 4 จีโนไทป์และ 4 ฟีโนไทป์",
        ("หาจีโนไทป์ของพ่อแม่จากข้อมูลครอบครัว", "แยกแกมีตทีละยีน แล้วจับคู่"),
        "Recast on four drawn children, only one of whom fits each couple."),
    24: (5, "where-the-extra-21-came-from", "ที่มาของโครโมโซมคู่ที่ 21 เกิน", "ความผิดปกติของโครโมโซม",
        "What follows when Down syndrome comes from sister chromatids of chromosome 21 failing to part in the mother.", "",
        "ถ้าผิดพลาดในไมโอซิส I ลูกได้ฮอมอโลกัสทั้งสองแท่งของแม่ ถ้าผิดพลาดในไมโอซิส II ลูกได้แท่งเดียวกันสองชุด การแลกเปลี่ยนชิ้นส่วนทำให้ยีนบางตำแหน่งต่างกันได้",
        ("นับโครโมโซมที่มาจากพ่อและแม่", "เทียบแท่งที่มาจากคนเดียวกันว่าเหมือนหรือต่าง"),
        "Recast on four children's chromosomes, without crossing over."),
    25: (5, "rabbit-coat-alleles", "มัลติเพิลแอลลีลของสีขนกระต่าย", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Chance of two agouti does and one chinchilla buck in a litter of three from an agouti buck and a true-breeding himalayan doe with an earlier chinchilla young.", "",
        "ยีนที่มีหลายแอลลีลเรียงลำดับความเด่น แต่ละตัวมีเพียงสองแอลลีล ฟีโนไทป์เป็นไปตามแอลลีลที่เด่นกว่า",
        ("หาจีโนไทป์ของพ่อแม่จากลูกที่เกิดแล้ว", "เขียนลูกทุกแบบ แล้วใช้แอลลีลที่เด่นกว่าบอกสี"),
        "The paper's c(ch), c(h) and c are written c1, c2 and c3."),
    26: (6, "carriers-in-a-haemophilia-family", "พงศาวลีของโรคฮีโมฟีเลีย", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Which statement about a four-generation pedigree of haemophilia, with MN blood groups, is right.", "Pedigree of four generations with nine affected males.",
        "ชายที่เป็นโรคให้แอลลีลกับลูกสาวทุกคนแต่ไม่ให้ลูกชาย ลูกสาวของแม่ที่เป็นพาหะมีโอกาสเป็นพาหะ 1/2 ชายที่ไม่เป็นโรคไม่มีแอลลีลนี้",
        ("หาแม่ของชายที่เป็นโรค ซึ่งต้องเป็นพาหะ", "ตามโครโมโซม X จากพ่อไปลูกสาว และจากแม่ไปลูกทุกคน"),
        "Recast on an original family of three generations."),
    27: (6, "new-combinations-in-f2", "การผสมสองลักษณะกับลักษณะแบบใหม่", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Which of Mendel's crosses gives F2 forms seen in neither P nor F1.", "",
        "เมื่อผสมสองลักษณะ แอลลีลของยีนต่างคู่แยกกันอย่างอิสระ รุ่น F₂ จึงมีการรวมลักษณะแบบใหม่ที่ไม่พบในรุ่น P และ F₁",
        ("เขียนชนิดของเมล็ดที่พบในแต่ละรุ่น", "หาชนิดที่มีเฉพาะในรุ่น F₂"),
        "Recast on four drawn pea crosses."),
    28: (6, "ends-left-by-restriction-enzymes", "ปลายดีเอ็นเอจากเอนไซม์ตัดจำเพาะ", "เทคโนโลยีทางดีเอ็นเอ",
        "Which is not a property of the restriction enzymes used in ordinary gene cloning.", "",
        "เอนไซม์ตัดจำเพาะที่ใช้โคลนยีนพบในแบคทีเรีย ตัดที่ลำดับจำเพาะ ไม่ใช้ ATP และให้ปลายเหนียวหรือปลายทู่",
        ("หารอยตัดของแต่ละสาย", "ถ้าตรงกันเป็นปลายทู่ ถ้าเหลื่อมกันเป็นปลายเหนียว"),
        "Sites drawn are those of EcoRI, SmaI and PstI, and a one-strand cut."),
    29: (6, "comparing-dna-profiles", "ลายพิมพ์ดีเอ็นเอจาก PCR", "เทคโนโลยีทางดีเอ็นเอ",
        "In which case can PCR show a genetic difference.", "",
        "PCR แสดงความต่างได้เมื่อลำดับดีเอ็นเอต่างกัน แฝดแท้และพืชจากเนื้อเยื่อต้นเดียวกันมีแถบเหมือนกัน ดีเอ็นเอที่ปนเปื้อนทำให้มีแถบเพิ่ม",
        ("นับแถบในแต่ละตัวอย่าง", "หาแถบที่ตรงกันและแถบที่เกินมา"),
        "Recast on four original gels."),
    30: (6, "vectors-for-carrying-genes", "พาหะนำยีนเข้าสู่เซลล์", "เทคโนโลยีทางดีเอ็นเอ",
        "Which vector carries a gene into human cells in gene therapy.", "",
        "ไวรัสที่ถูกทำให้ไม่ก่อโรคและถุงลิพิดใช้นำยีนเข้าเซลล์มนุษย์ พลาสมิดใช้ในแบคทีเรีย และ Agrobacterium ใช้กับพืช",
        ("ดูว่าต้องการนำยีนเข้าเซลล์ชนิดใด", "เลือกพาหะที่เข้าสู่เซลล์ชนิดนั้นได้"),
        "Recast on four original carriers. Plasmids are also used in human cells, but mostly inside another carrier."),
    31: (6, "human-proteins-made-in-bacteria", "โปรตีนมนุษย์จากแบคทีเรีย", "การสังเคราะห์โปรตีน",
        "Why a human protein made in E. coli has the right primary structure but does not work.", "",
        "โปรตีนที่มีลำดับกรดอะมิโนถูกต้องจะทำงานได้ต่อเมื่อพับม้วนถูกต้อง แบคทีเรียอาจพับโปรตีนมนุษย์ผิด และตัดอินทรอนไม่ได้",
        ("ตรวจลำดับและความยาวของสายกรดอะมิโน", "ถ้าถูกต้องแล้ว ให้ดูการพับม้วน"),
        "Recast on four drawn products."),
    32: (6, "steps-of-rt-pcr", "ขั้นตอนการวัดการแสดงออกของยีน", "เทคโนโลยีทางดีเอ็นเอ",
        "The order of steps when gene expression is measured from mRNA.", "",
        "การวัด mRNA เริ่มจากสกัด RNA เปลี่ยนเป็นดีเอ็นเอด้วย reverse transcription เพิ่มจำนวนด้วย PCR แล้วแยกด้วย electrophoresis",
        ("หาสารที่แต่ละขั้นตอนใช้และสารที่ได้", "เรียงให้สารที่ได้เป็นสารที่ขั้นต่อไปใช้"),
        "Recast on four drawn steps."),
    33: (7, "kinds-of-point-mutation", "ชนิดของมิวเทชันเฉพาะที่", "มิวเทชัน",
        "Which statement says what a mutation is.", "",
        "มิวเทชันคือการเปลี่ยนลำดับเบสที่เกิดขึ้นเองหรือถูกชักนำ และถ่ายทอดได้ ผลต่อโปรตีนขึ้นกับว่าโคดอนเปลี่ยนไปอย่างไร",
        ("หาเบสที่เปลี่ยนหรือเพิ่ม", "อ่านโคดอนใหม่ แล้วเทียบกรดอะมิโน"),
        "Recast on four changes to one short sequence."),
    34: (7, "drift-selection-and-gene-flow", "สาเหตุที่ความถี่แอลลีลเปลี่ยน", "วิวัฒนาการ",
        "Which is not a result of genetic drift.", "",
        "genetic drift เปลี่ยนความถี่แอลลีลโดยบังเอิญ เช่น คอขวดและผู้ก่อตั้ง ส่วนการคัดเลือกโดยธรรมชาติขึ้นกับความเหมาะสมของลักษณะ",
        ("ดูว่าประชากรเปลี่ยนเพราะตาย ย้ายออก หรือย้ายเข้า", "ถ้าตาย ให้ดูว่าลักษณะมีผลต่อการรอดหรือไม่"),
        "Recast on four drawn beetle populations."),
    35: (7, "barriers-between-flower-species", "กลไกแยกการสืบพันธุ์ของพืชดอก", "วิวัฒนาการ",
        "Which barrier keeps two plant species apart when pollen lands on the stigma but no tube grows.", "",
        "ถ้าเรณูไปถึงยอดเกสรตัวเมียของอีกสปีชีส์แต่หลอดเรณูไม่งอก เป็น gametic isolation ส่วนเวลา โครงสร้าง และพฤติกรรมกั้นก่อนถึงขั้นนี้",
        ("ดูว่าเรณูไปถึงยอดเกสรตัวเมียหรือไม่", "ถ้าไม่ถึง หาว่าเวลา รูปร่าง หรือผู้ผสมเกสรเป็นตัวกั้น"),
        "Recast on four drawn pairs of flowers."),
    36: (7, "fate-of-hybrids", "ชะตากรรมของลูกผสมข้ามสปีชีส์", "วิวัฒนาการ",
        "Which barrier it is when hybrids live and breed but the second generation is weak.", "",
        "ลูกผสมตายก่อนโตเป็น hybrid inviability โตแต่เป็นหมันเป็น hybrid sterility ถ้ารุ่นแรกมีลูกได้แต่รุ่นที่สองอ่อนแอเป็น hybrid breakdown",
        ("ดูว่ารุ่น F₁ โตและมีลูกได้หรือไม่", "ถ้ามีลูก ให้ดูความแข็งแรงของรุ่น F₂"),
        "Recast on four drawn lines."),
    37: (7, "divisions-in-a-flower", "การแบ่งเซลล์ในดอก", "การสืบพันธุ์ของพืชดอก",
        "Which statements about division in forming pollen and the embryo sac are right.", "",
        "มาเธอร์เซลล์ 2n แบ่งไมโอซิสได้สปอร์ n สี่เซลล์ จากนั้นเรณู สเปิร์ม และถุงเอ็มบริโอเกิดจากไมโทซิสทั้งหมด",
        ("หาจุดที่จำนวนโครโมโซมลดจาก 2n เป็น n", "การแบ่งหลังจากนั้นเป็นไมโทซิส"),
        "Recast on an original diagram of both lines."),
    38: (7, "two-generations-in-a-flower", "สปอโรไฟต์และแกมีโทไฟต์ในดอก", "การสืบพันธุ์ของพืชดอก",
        "Which pair names a sporophyte part and then a gametophyte part.", "",
        "กลีบ เกสร และรังไข่เป็นส่วนของสปอโรไฟต์ (2n) ส่วนเรณูที่งอกหลอดและถุงเอ็มบริโอเป็นแกมีโทไฟต์ (n)",
        ("ดูว่าส่วนนั้นเจริญจากสปอร์หรือไม่", "ถ้าใช่เป็นแกมีโทไฟต์ ถ้าไม่ใช่เป็นสปอโรไฟต์"),
        "Recast on an original cut flower. An ovule is a sporophyte part that holds the gametophyte, so ก and ข fail."),
    39: (7, "parts-of-a-sunflower-head", "ส่วนประกอบของช่อดอกทานตะวัน", "การสืบพันธุ์ของพืชดอก",
        "Which statement about a sunflower is wrong.", "",
        "ทานตะวันเป็นช่อดอก ดอกย่อยวงนอกไม่สมบูรณ์เพศ ดอกย่อยวงในสมบูรณ์เพศและเจริญเป็นผล แผ่นสีเขียวด้านนอกคือใบประดับ",
        ("แยกดอกย่อยวงนอกและวงใน", "ส่วนที่รองรับทั้งช่อคือฐานดอกร่วมและใบประดับ"),
        "Recast on an original cut head."),
    40: (7, "where-seeds-keep-food", "แหล่งสะสมอาหารในเมล็ด", "การสืบพันธุ์ของพืชดอก",
        "Which group of plants all make seeds without endosperm.", "",
        "เมล็ดถั่ว มะขาม บัว และทานตะวันสะสมอาหารในใบเลี้ยง ส่วนละหุ่ง ข้าว และข้าวโพดยังมีเอนโดสเปิร์มเมื่อเมล็ดแก่",
        ("ดูว่าส่วนใหญ่ของเมล็ดเป็นใบเลี้ยงหรือเอนโดสเปิร์ม", "ดูจำนวนใบเลี้ยงและเปลือกที่หุ้ม"),
        "Recast on four cut seeds and fruits."),
    41: (7, "underground-stems-and-roots", "ลำต้นใต้ดินและรากสะสมอาหาร", "เนื้อเยื่อและโครงสร้างของพืช",
        "Which group is made up of stems only.", "",
        "มันฝรั่ง ขิง ข่า และเผือกเป็นลำต้นใต้ดินเพราะมีตาหรือข้อปล้อง ส่วนมันเทศ มันสำปะหลัง และมันแกวเป็นราก",
        ("มองหาตา ข้อ และปล้อง", "ถ้าไม่มีและมีรากแขนงแตกออก เป็นราก"),
        "Recast on four drawn plants."),
    42: (8, "what-shoot-meristems-become", "เนื้อเยื่อเจริญที่ปลายยอด", "เนื้อเยื่อและโครงสร้างของพืช",
        "Fill in a table of plant tissues, the meristems they come from and what they do.", "",
        "โพรโทเดิร์มเจริญเป็นเอพิเดอร์มิส โพรแคมเบียมเป็นไซเล็มและโฟลเอ็มปฐมภูมิ เนื้อเยื่อเจริญพื้นเป็นคอร์เทกซ์ พิธ และคอลเลงคิมา ส่วนแคมเบียมท่อลำเลียงให้เนื้อเยื่อทุติยภูมิ",
        ("แยกเนื้อเยื่อปฐมภูมิจากทุติยภูมิ", "จับคู่ตามตำแหน่งในปลายยอด"),
        "The table is recast on an original section of a shoot tip."),
    43: (8, "which-cells-have-secondary-walls", "ผนังปฐมภูมิและทุติยภูมิ", "เนื้อเยื่อและโครงสร้างของพืช",
        "Which statement about primary and secondary walls of plant cells is right.", "",
        "เซลล์ที่มีชีวิตเมื่อโตเต็มที่ เช่น หลอดตะแกรงและคอลเลงคิมา มีเฉพาะผนังปฐมภูมิ ส่วนเวสเซลและสเกลอรีดมีผนังทุติยภูมิที่มีลิกนิน",
        ("ดูว่าเซลล์มีชีวิตเมื่อทำหน้าที่หรือไม่", "ผนังทุติยภูมิพบในเซลล์ที่แข็งและมักตายแล้ว"),
        "Recast on four drawn cells."),
    44: (8, "what-changes-transpiration", "ปัจจัยที่มีผลต่อการคายน้ำ", "การลำเลียงของพืช",
        "Which statements about transpiration are right.", "",
        "พืชคายน้ำทางใบ ลำต้น ดอก และผล ลมทำให้คายน้ำเร็วขึ้น ความชื้นสูงทำให้ช้าลง และแรงดึงจากการคายน้ำพาน้ำขึ้นยอด",
        ("หาว่าส่วนใดของพืชคายน้ำได้", "ดูลมและความชื้นรอบใบ"),
        "Recast on four original potometers."),
    45: (8, "ways-ions-cross-a-root", "การลำเลียงไอออนผ่านราก", "การลำเลียงของพืช",
        "Which statement about potassium entering roots and reaching leaves is wrong.", "",
        "รากดูดไอออนโดยใช้พลังงานจาก ATP ไอออนไปได้ทั้ง symplast และ apoplast แต่ต้องเข้าเซลล์ที่เอนโดเดอร์มิสเพราะแถบแคสพาเรียนกั้นผนังเซลล์",
        ("ดูว่าไอออนผ่านเยื่อหุ้มเซลล์ที่ใด", "ตามเส้นทางไปถึงเอนโดเดอร์มิส"),
        "Potassium channels can also let the ion in passively when the soil is rich in it; the paper wants the usual active uptake."),
    46: (8, "pressure-flow-in-phloem", "การลำเลียงอาหารในโฟลเอ็ม", "การลำเลียงของพืช",
        "Which statement about food transport in plants is right.", "",
        "พืชลำเลียงซูโครสในโฟลเอ็มด้วยความต่างของความดันระหว่างแหล่งสร้างกับแหล่งรับ การนำน้ำตาลเข้าโฟลเอ็มต้องใช้พลังงาน",
        ("หาจุดที่น้ำตาลเข้าและออก", "น้ำตามน้ำตาลเข้าไป ความดันสูงที่แหล่งสร้าง"),
        "Recast on an original diagram."),
    47: (8, "auxin-and-bending-to-light", "ออกซินกับการโค้งเข้าหาแสง", "ฮอร์โมนพืชและการตอบสนอง",
        "Which statement about a picture of a seedling bending to light is right.", "Diagram of a seedling bending to light, with cells on the shaded side longer.",
        "เมื่อแสงมาจากด้านเดียว auxin เคลื่อนไปด้านมืดและทำให้เซลล์ด้านนั้นยืดมากกว่า ยอดจึงโค้งเข้าหาแสง ต้องมีปลายยอดที่รับแสงได้",
        ("ดูว่ามีปลายยอดหรือไม่ และรับแสงหรือไม่", "ดูว่าแสงมาด้านเดียวหรือเท่ากันทุกด้าน"),
        "Recast on four original seedlings."),
    48: (9, "aba-and-ga-in-germination", "ABA และ GA กับการงอกของเมล็ด", "ฮอร์โมนพืชและการตอบสนอง",
        "Which conclusion from a table of germination with ABA and GA is wrong.", "Table of germination in four treatments.",
        "ABA ยับยั้งการงอก GA กระตุ้นการงอกและลดผลของ ABA ชุดน้ำกลั่นใช้เป็นตัวเทียบ",
        ("เทียบแต่ละชุดกับชุดควบคุม", "ชุดที่เติมสองสารอยู่ระหว่างชุด ABA กับชุดควบคุม"),
        "The paper's percentages are drawn as dishes of 20 seeds."),
    49: (9, "night-length-and-flowering", "ความยาวช่วงมืดกับการออกดอก", "ฮอร์โมนพืชและการตอบสนอง",
        "Which statement about a chart of day length and flowering in chrysanthemum is right.", "Chart of three light schedules with the plant's response.",
        "พืชวันสั้นออกดอกเมื่อช่วงมืดต่อเนื่องยาวกว่าช่วงวิกฤต แสงที่คั่นหรือต่อช่วงสว่างทำให้ไม่ออกดอก",
        ("หาช่วงมืดต่อเนื่องที่ยาวที่สุด", "เทียบกับช่วงมืดวิกฤต"),
        "Recast on four original schedules with a stated critical night."),
    50: (9, "tropisms-and-turgor-movements", "การเคลื่อนไหวของพืช", "ฮอร์โมนพืชและการตอบสนอง",
        "Which statement about a Venus flytrap is wrong.", "Photograph of an open Venus flytrap.",
        "tropism มีทิศสัมพันธ์กับทิศของสิ่งเร้า ส่วนการหุบของกาบหอยแครงเกิดจากความดันเต่งที่เปลี่ยน ไม่ขึ้นกับทิศของสิ่งเร้า",
        ("ระบุสิ่งเร้า", "ดูว่าทิศการเคลื่อนไหวขึ้นกับทิศสิ่งเร้าหรือไม่"),
        "Recast on four original drawings."),
}


def _write(path, data, indent=2):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


def _state():
    done = len(ITEMS)
    return (f"{'COMPLETE' if done == TOTAL else 'PARTIAL'} {done}/{TOTAL}: questions {', '.join(map(str, sorted(ITEMS)))} have independent "
            "solvers, generators and knowledge claims" + ("" if done == TOTAL else "; the other questions are pending")
            + ". The text layer is readable; figures and tables are read from rendered pages.")


def main():
    items, digest = [], []
    for number, (page, slug, title, topic, source, figure, statement, steps, note) in sorted(ITEMS.items()):
        key = f"biology.posn2568_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2568",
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
                 "paraphrased from the text layer and rendered pages", ""]
        for item in digest:
            lines += [f"## {item['number']}", ""]
            if item["figure"]:
                lines += [f"*(figure on p.{item['pages'][0]})*", ""]
            lines += [item["stem"], "", f"**ตอบ** {item['answer']}", ""]
        target = bank / "_digest" / Path(SOURCE).with_suffix(".md")
        target.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
