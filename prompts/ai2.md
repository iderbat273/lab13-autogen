# AI 2 — Claude

- Provider: Anthropic
- Model: Claude Sonnet 5.5
- Date: 2026-12-15
- Iteration: Initial generation

## Prompt

Доорх Python модульд орчин үеийн pytest тестүүд бич.

Шаардлага:
1. Docstring доторх спецификацийг oracle болгон ашигла.
2. Бүх дөрвөн функцийг төлөөлөх тест бич.
3. Зааг утгууд болон алдааны замуудыг шалга.
4. pytest.mark.parametrize ашигла.
5. Эхний хувилбарт 18-аас ихгүй тестийн кейс бич.
6. calc.py эх кодыг өөрчилж болохгүй.
7. Хүлээгдэж буй үр дүнг одоогийн кодын зан төлөвөөс
   бус, спецификациас тодорхойл.
8. Одоогоор xfail тэмдэглэгээ бүү нэм.
9. Зөвхөн ажиллах test_calc.py кодыг буцаа.

BEGIN calc.py
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam

END calc.py

## Iteration 1 — Coverage feedback

- AI: Claude
- Model: Claude Sonnet 5.5
- Date: 2026-12-15

Таны өмнө үүсгэсэн 18 pytest кейсийг ажиллууллаа.

Үр дүн:

- Passed: 17
- Failed: 1
- Line coverage: 87.2% (34/39)
- Branch coverage: 83.3% (25/30)
- Missing lines: 53, 56, 63, 65, 67

Хамрагдаагүй мөрүүдэд зориулж нэмэлт pytest тестүүд
үүсгэнэ үү.

Шаардлага:
1. Өмнөх тестүүдийг устгахгүй.
2. calc.py эх кодыг өөрчлөхгүй.
3. Docstring спецификацийг oracle болгон ашиглана.
4. pytest.mark.parametrize ашиглана.
5. Нэмэлт тестүүдийг test_coverage.py файлд
   байрлуулахаар зөвхөн Python код буцаана.
6. Өмнөх тестийн багцыг бүхэлд нь дахин бичихгүй.
