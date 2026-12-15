# Лаборатори №13 — Автомат тест үүсгэлт

**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест

**Оюутан:** Батсайхан овогтой Идэрбат

**Оюутны код:** B242270075

## Ажлын орчин

- Debian GNU/Linux 13.7 (trixie)
- Git 2.47.3

### python3 --version

    Python 3.13.5

### pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"

    hypothesis==6.170.36
    mutmut==3.10.0
    pynguin==0.48.0
    pytest==8.4.2
    pytest-cov==7.1.0

Dependency check: No broken requirements found.

Smoke test: A.

## Ажлын зорилго

Нэг ижил calc.py модуль дээр Pynguin, Hypothesis
болон LLM-д суурилсан автомат тест үүсгэлтийн
хамралт, алдаа илрүүлэх чадвар, чанарыг харьцуулна.

Эх кодыг лабораторийн турш өөрчлөхгүй.

## A. Pynguin — Хайлтад суурилсан тест үүсгэлт

### A.1. Туршилтын тохиргоо

- Maximum search time: 60 секунд
- Бай модуль: calc
- Тестийн хавтас: tests_pynguin/
- Pynguin exit code: 0

### A.2. Үр дүн

| Үзүүлэлт | Утга |
|---|---:|
| Нийт тест | 28 |
| Passed | 26 |
| Xfailed | 2 |
| Failed | 0 |
| Line coverage | 38/39 = 97.4% |
| Branch coverage | 29/30 = 96.7% |
| Хамрагдаагүй мөр | 53 |
| Pytest exit code | 0 |

Line болон Branch coverage-ийг covpct.py ашиглан
results/cov-pynguin.json файлаас тусад нь тооцсон.

### A.3. Үүсгэсэн тестүүдийн ажиглалт

1. test_0: letter_grade(60) == "D" гэсэн assertion
   үүсгэсэн. Энэ нь дүнгийн зааг утгыг шалгаж байна.

2. test_6: total_score(0, 0, 7, 7, 7) == 21
   гэсэн буцаах утгыг шалгасан. Ажигласан утгыг
   regression assertion болгон хадгалсан.

3. test_9: scholarship(3.4, 0, 0) == 50 гэсэн
   assertion үүсгэсэн. Энэ нь спецификацитай
   тохирч байгаа ч одоогийн зан төлөвөөс үүссэн.

Хүний бичсэн тест спецификаци болон бизнес дүрэмд
үндэслэн хүлээгдэж буй үр дүнг тодорхойлдог.
Pynguin нь ажиллуулалтын үед ажигласан үр дүнг
regression assertion болгон хадгалдаг.

### A.4. XFAIL тэмдэглэгээ

test_1 болон test_15 тестүүдэд Pynguin автоматаар
@pytest.mark.xfail(strict=True) тэмдэглэгээ тавьсан.

test_1 нь gpa функцэд жагсаалтын оронд True утга
дамжуулдаг. test_15 нь total_score функцэд
тохиромжгүй төрлийн утгууд дамжуулдаг.

Эдгээр нь хүлээгдэж буй бүтэлгүйтлийг тэмдэглэсэн
болохоос нуугдсан алдааг илрүүлсний баталгаа биш.
strict=True үед тест гэнэт амжилттай болбол
XPASS нь тестийн багцыг улаан болгоно.

### A.5. Нуугдсан алдааг илрүүлсэн эсэх

Pynguin-ийн энэ ажиллуулалтаар нуугдсан алдааг
илрүүлсэн нотолгоо гараагүй.

Line coverage 97.4%, Branch coverage 96.7% байгаа нь
кодын ихэнх мөр, салаа ажилласныг харуулж байна.
Гэвч одоогийн зан төлөвт үндэслэсэн assertion нь
алдаатай зан төлөвийг зөв мэт хадгалах боломжтой
тул өндөр хамралт нь алдаагүй гэсэн баталгаа биш.

### A.6. Нотолгооны файлууд

- results/environment.txt
- results/pynguin-run.txt
- results/pytest-pynguin.txt
- results/cov-pynguin.json
- results/covpct-pynguin.txt
- results/pytest-pynguin-xfail.txt

### A.7. XFAIL оношилгоо

XFAIL тестүүдийн бодит exception-ийг шалгахын тулд
--runxfail сонголтоор нэмэлт ажиллуулалт хийсэн.
Энэ оношилгоо нь тестийн эх кодыг өөрчлөөгүй.

Нотолгоо: results/pytest-pynguin-xfail-diagnostic.txt.

Pynguin-ийн логийн мөрийн төгсгөлийн илүүдэл хоосон
зайг цэвэрлэсэн бөгөөд гаралтын агуулгыг өөрчлөөгүй.
