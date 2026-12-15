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

Pynguin-ийн XFAIL оношилгооны бодит үр дүн:

- test_1: TypeError: 'bool' object is not iterable.
- test_15: TypeError: '<' not supported between
  instances of 'str' and 'int'.

Эдгээр нь буруу төрлийн оролтоос үүссэн exception
бөгөөд нуугдсан тоон заагийн алдааг илрүүлээгүй.

## B. Hypothesis — Шинж чанарт суурилсан тест

### B.1. Шинж чанарууд

Нийт 22 тестийн функц бичсэн бөгөөд 21 нь
Hypothesis ашиглан оролтууд үүсгэдэг.

| Шинж чанар | Төрөл |
|---|---|
| Үсгэн дүнгийн зөв олонлог | Гаралтын олонлог |
| Үсгэн дүнгийн монотон чанар | Монотон |
| GPA 0-4 хооронд байх | Мужийн инвариант |
| Дүнгийн жагсаалтыг давхардуулах | Метаморф |
| Тэтгэлгийн зөв олонлог | Гаралтын олонлог |
| Зөрчилтэй үед тэтгэлэг 0 | Бизнес дүрэм |
| Нийт оноо 0-100 байх | Мужийн инвариант |
| Тэтгэлгийн монотон чанар | Монотон |
| Хүчингүй оролтод ValueError | Алдааны гэрээ |

total_score функцийн таван талбар тус бүрд
доод болон дээд хязгаарын гаднах оролтыг
бие даан шалгасан 10 тест бичсэн.

| Талбар | Доод хязгаар | Дээд хязгаар |
|---|---:|---:|
| att | 0 | 10 |
| lab | 0 | 40 |
| quiz1 | 0 | 10 |
| quiz2 | 0 | 10 |
| exam | 0 | 30 |

Нэг талбарыг хүчингүй утгаар үүсгэж, бусад
дөрвөн талбарыг хүчинтэй мужид хадгалсан.
Талбар бүрийн алдааны гэрээг max_examples=200
тохиргоотой шалгасан.

### B.2. Нуугдсан алдааг илрүүлсэн RED туршилт

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 22 |
| Passed | 21 |
| Failed | 1 |
| Exit code | 1 |

Унасан тест: test_total_score_lab_above.

Hypothesis-ийн shrinking үр дүн:

    Failing test case: test_total_score_lab_above(
        valid=(0, 0, 0, 0, 0),
        invalid=41,
    )

Бодитоор шалгагдсан оролт:

    total_score(0, 41, 0, 0, 0)

Хүлээгдэж буй үр дүн: ValueError.

Бодит үр дүн: DID NOT RAISE ValueError.

Спецификацид lab 0-40 хооронд байх ёстой.
calc.py-ийн 62-р мөрөнд lab > 50 гэж шалгасан
тул 41 гэсэн хүчингүй утгыг зөвшөөрч байна.

Алдаа нь тестийн буруу хүлээлт биш, кодын
спецификацийн зөрчил юм.

Pynguin-ийн өндөр хамралт энэ алдааг илрүүлээгүй.
Hypothesis-ийн алдааны гэрээ тухайн зөрчлийг илрүүлсэн.

Нотолгоо:

- results/hypothesis-bug.txt
- results/hypothesis-counterexample.txt

### B.3. Сөрөг жишээг тогтмол болгох

Илэрсэн сөрөг жишээг дараах байдлаар тогтоосон.

    @example(valid=(0, 0, 0, 0, 0), invalid=41)

test_total_score_lab_above тестэд
@pytest.mark.xfail(strict=True) тэмдэглэгээ нэмсэн.

Ингэснээр шинэ clone дээр Hypothesis-ийн өмнөх
өгөгдлийн сан байхгүй байсан ч сөрөг жишээ заавал
ажиллана. Алдаа засагдвал strict=True тохиргооны
улмаас XPASS үүсэж тестийн багц улаан болно.

Нэмэлт ажиллуулалтын бодит үр дүн:

    total_score(0, 41, 0, 0, 0) = 41

calc.py файлыг өөрчлөөгүй.

### B.4. Эцсийн хамралт

| Үзүүлэлт | Утга |
|---|---:|
| Нийт тест | 22 |
| Passed | 21 |
| Xfailed | 1 |
| Failed | 0 |
| Line coverage | 39/39 = 100.0% |
| Branch coverage | 30/30 = 100.0% |
| Pytest exit code | 0 |

Нотолгооны файлууд:

- results/pytest-hypothesis.txt
- results/cov-hypothesis.json
- results/covpct-hypothesis.txt

Хамралтыг covpct.py ашиглан JSON файлаас тооцсон.

## C. LLM-д суурилсан тест үүсгэлт

### C.1. AI 1 — ChatGPT (GPT-6.2)

Огноо: 2026-12-15.

Эхний prompt болон calc.py кодыг prompts/ai1.md
файлд бүрэн хадгалсан.

ChatGPT-д өмнөх A/B туршилтын мэдээлэл харагдаж
байсан тул энэ нь бүрэн хараат бус сохор
туршилт биш гэдгийг анхаарна.

#### Эхний хэмжилт

| Үзүүлэлт | Утга |
|---|---:|
| Нийт тест | 18 |
| Passed | 17 |
| Failed | 1 |
| Line coverage | 34/39 = 87.2% |
| Branch coverage | 25/30 = 83.3% |
| Exit code | 1 |

Хамрагдаагүй мөрүүд: 47, 56, 63, 65, 67.

#### Улаан тестийн ангилал

| Тест | Алдааны мөр | Ангилал | Авах арга хэмжээ |
|---|---|---|---|
| test_total_score_lab_above_max | test_calc.py:65, calc.py:62 | Кодын алдаа | strict xfail тэмдэглэгээгээр хадгалах |

Спецификацид lab 0-40 хооронд байх ёстой тул
lab=41 үед ValueError үүсэх шаардлагатай.

AI-ийн хүлээлт зөв бөгөөд эх код буруу байна.
Эхний хэмжилтээр AI-ийн hallucination илрээгүй.

Нотолгоо:

- results/pytest-ai1-before.txt
- results/cov-ai1-before.json
- results/covpct-ai1-before.txt

#### Coverage-д суурилсан давталт

Эхний хэмжилтийн Missing мөрүүд болох
47, 56, 63, 65, 67-г ChatGPT-д өгч
15 нэмэлт тестийн кейс үүсгүүлсэн.

Нэмэлт тест: tests_ai1/test_coverage.py.

Нуугдсан алдааг илрүүлсэн тестийг устгаагүй,
xfail(strict=True) тэмдэглэгээгээр хадгалсан.

| Үзүүлэлт | Өмнө | Дараа |
|---|---:|---:|
| Нийт тест | 18 | 33 |
| Passed | 17 | 32 |
| Failed | 1 | 0 |
| Xfailed | 0 | 1 |
| Line coverage | 87.2% | 100.0% |
| Branch coverage | 83.3% | 100.0% |

Line coverage 12.8 нэгж хувиар, Branch coverage
16.7 нэгж хувиар нэмэгдсэн.

Давталтын дараа бүх 39 мөр, 30 салаа хамрагдсан.
Хамрагдаагүй мөр үлдээгүй.

Нотолгоо:

- results/pytest-ai1-after.txt
- results/cov-ai1-after.json
- results/covpct-ai1-after.txt

### C.2. AI 2 — Claude (Sonnet 5.5)

Үйлдвэрлэгч: Anthropic.

Огноо: 2026-12-15.

ChatGPT-тэй ижил эхний prompt болон calc.py
модулийг ашигласан.

Загварын нэрийг оюутны Claude чатны мэдээллээр
бүртгэсэн.

Prompt: prompts/ai2.md.

#### Эхний хэмжилт

| Үзүүлэлт | Утга |
|---|---:|
| Нийт тест | 18 |
| Passed | 17 |
| Failed | 1 |
| Line coverage | 34/39 = 87.2% |
| Branch coverage | 25/30 = 83.3% |
| Exit code | 1 |

Хамрагдаагүй мөрүүд: 53, 56, 63, 65, 67.

#### Улаан тестийн ангилал

| Тест | Алдааны мөр | Ангилал | Авах арга хэмжээ |
|---|---|---|---|
| test_total_score_out_of_range[10-41-10-10-30] | test_calc.py:76, calc.py:62 | Кодын алдаа | Тухайн параметрт strict xfail нэмэх |

Claude дараах сөрөг жишээг үүсгэсэн.

    total_score(10, 41, 10, 10, 30)

Хүлээгдэж буй үр дүн: ValueError.
Бодит үр дүн: DID NOT RAISE ValueError.

Лабораторийн оноо 0-40 байх шаардлагыг
эх код зөрчсөн байна.

AI-ийн хүлээлт зөв бөгөөд код буруу байгаа тул
энэ тестийг устгахгүй.

AI-ийн hallucination илрээгүй.

Нотолгоо:

- results/pytest-ai2-before.txt
- results/cov-ai2-before.json
- results/covpct-ai2-before.txt
- results/ai2-counterexample.txt

#### Coverage-д суурилсан давталт

Эхний хэмжилтийн Missing мөрүүд болох
53, 56, 63, 65, 67-г Claude-д өгч
19 нэмэлт тестийн кейс үүсгүүлсэн.

Нэмэлт тест: tests_ai2/test_coverage.py.

Нуугдсан алдааг илрүүлсэн зөвхөн нэг параметрт
pytest.mark.xfail(strict=True) нэмсэн бөгөөд
бусад параметрийн хэвийн ажиллагааг хадгалсан.

Сөрөг жишээний нэмэлт ажиллуулалт:

    total_score(10, 41, 10, 10, 30) = 101

Энэ нь лабораторийн оноо 0-40 байх болон
нийт оноо 0-100 байх хоёр шаардлагыг зөрчиж байна.

| Үзүүлэлт | Өмнө | Дараа |
|---|---:|---:|
| Нийт тест | 18 | 37 |
| Passed | 17 | 36 |
| Failed | 1 | 0 |
| Xfailed | 0 | 1 |
| Line coverage | 87.2% | 100.0% |
| Branch coverage | 83.3% | 100.0% |
| Exit code | 1 | 0 |

Line coverage 12.8 нэгж хувиар, Branch coverage
16.7 нэгж хувиар нэмэгдсэн.

Давталтын дараа бүх 39 мөр, 30 салаа хамрагдсан.
Хамрагдаагүй мөр үлдээгүй.

Нотолгоо:

- results/pytest-ai2-after.txt
- results/cov-ai2-after.json
- results/covpct-ai2-after.txt
- prompts/ai2-iteration1.txt

## D. Аргуудын нэгдсэн харьцуулалт

| Арга | Нийт тест | Passed | Xfailed | Line % | Branch % | Нуугдсан алдаа илрүүлсэн |
|---|---:|---:|---:|---:|---:|---|
| Pynguin | 28 | 26 | 2 | 97.4% | 96.7% | Үгүй |
| Hypothesis | 22 | 21 | 1 | 100.0% | 100.0% | Тийм |
| ChatGPT (GPT-6.2) | 33 | 32 | 1 | 100.0% | 100.0% | Тийм |
| Claude (Sonnet 5.5) | 37 | 36 | 1 | 100.0% | 100.0% | Тийм |

Хамралтын тоонуудыг дараах JSON файлуудаас
covpct.py ашиглан тооцсон.

- results/cov-pynguin.json
- results/cov-hypothesis.json
- results/cov-ai1-after.json
- results/cov-ai2-after.json

### LLM давталтын харьцуулалт

| AI | Line өмнө | Line дараа | Branch өмнө | Branch дараа | Нэмэлт кейс |
|---|---:|---:|---:|---:|---:|
| ChatGPT | 87.2% | 100.0% | 83.3% | 100.0% | 15 |
| Claude | 87.2% | 100.0% | 83.3% | 100.0% | 19 |

### Нуугдсан алдааны харьцуулалт

| Арга | Сөрөг жишээ | Хүлээгдсэн | Бодит |
|---|---|---|---|
| Pynguin | Илрээгүй | - | - |
| Hypothesis | total_score(0,41,0,0,0) | ValueError | 41 |
| ChatGPT | total_score(0,41,0,0,0) | ValueError | 41 |
| Claude | total_score(10,41,10,10,30) | ValueError | 101 |

## E. Дүгнэлт

1. Pynguin богино хугацаанд 28 тест үүсгэж, өндөр хамралтад хүрсэн боловч нуугдсан алдааг илрүүлээгүй.

2. Хайлтад суурилсан regression assertion нь програмын одоогийн зан төлөвийг хадгалдаг тул буруу зан төлөвийг зөв гэж баталгаажуулах эрсдэлтэй.

3. Hypothesis нь талбар бүрийн алдааны гэрээг бие даан шалгаж, shrinking ашиглан lab=41 гэсэн сөрөг жишээг илрүүлсэн.

4. ChatGPT болон Claude хоёул спецификацид үндэслэн нуугдсан алдааг илрүүлэх тест үүсгэсэн.

5. Coverage-д суурилсан нэг давталтаар ChatGPT 33, Claude 37 тесттэй болж, хоёул 100 хувь мөр болон салааны хамралтад хүрсэн.

6. ChatGPT-д өмнөх туршилтын мэдээлэл харагдаж байсан учир энэхүү жижиг туршилтаар хоёр AI-ийн ерөнхий чадварыг эрэмбэлэх боломжгүй.

7. Лаборатори 9-ийн coverage хэмжилттэй адил өндөр хамралт нь код ажилласныг илэрхийлэх боловч програм алдаагүйг батлахгүй.

8. Лаборатори 11-ийн mutation testing нь assertion-ийн алдаа илрүүлэх мэдрэмжийг шалгадаг тул бүтцийн хамралтаас өөр чанарын хэмжүүр болдог.

9. Иймээс шинэ төсөлд хурдан regression тест үүсгэхэд Pynguin, бизнес дүрэм болон инвариант шалгахад Hypothesis, ойлгомжтой тест боловсруулахад LLM ашиглаж, эдгээр аргыг хослуулах нь үр дүнтэй.

## F. Бүх тестийн нэгдсэн шалгалт

Төслийн root хавтаснаас pytest ажиллуулсан.

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 120 |
| Passed | 115 |
| Xfailed | 5 |
| Failed | 0 |
| Line coverage | 39/39 = 100.0% |
| Branch coverage | 30/30 = 100.0% |
| Pytest exit code | 0 |

Нотолгоо:

- results/pytest-all.txt
- results/cov-all.json
- results/covpct-all.txt

Эх кодын Git blob hash:

    2d9de7b429a129229b51456eb8cda538f4e3cc76

Энэхүү hash нь Starter commit дахь calc.py
файлын hash-тай ижил байна.

## G. Нэмэлт даалгавар — Mutation testing

### G.1. Туршилтын тохиргоо

- mutmut: 3.10.0
- Бай модуль: calc.py
- Нэг багцад үүсгэсэн мутант: 107
- Maximum children: 2

Тестийн багц бүрийг тусдаа локал clone дээр
туршсан тул өмнөх mutation cache үр дүнд
нөлөөлөөгүй.

Тухайн clone-ийн pyproject.toml файл дахь
pytest_add_cli_args_test_selection тохиргоогоор
нэг тестийн багцыг сонгосон.

Командууд:

    mutmut run --max-children 2
    mutmut results

Үндсэн репозиторийн calc.py болон pyproject.toml
файлыг өөрчлөөгүй.

### G.2. Mutation score

Mutation score = Killed / Total * 100.

| Арга | Line % | Branch % | Нийт | Killed | Survived | Mutation score |
|---|---:|---:|---:|---:|---:|---:|
| Pynguin | 97.4% | 96.7% | 107 | 41 | 66 | 38.3% |
| Hypothesis | 100.0% | 100.0% | 107 | 59 | 48 | 55.1% |
| ChatGPT | 100.0% | 100.0% | 107 | 76 | 31 | 71.0% |
| Claude | 100.0% | 100.0% | 107 | 78 | 29 | 72.9% |

Дөрвөн ажиллуулалт бүгд exit code 0-тэй дууссан.

### G.3. Mutation testing-ийн дүгнэлт

Claude 78 мутант устгаж, энэ туршилтад хамгийн
өндөр mutation score буюу 72.9 хувьд хүрсэн.

ChatGPT 76, Hypothesis 59, Pynguin 41 мутант
устгасан.

Pynguin 97.4 хувийн line coverage-тэй боловч
mutation score нь 38.3 хувь байгаа нь coverage
болон assertion-ийн чанар өөр хэмжүүр болохыг
харуулсан.

Hypothesis болон хоёр AI ижил 100 хувийн
бүтцийн хамралттай ч mutation score ялгаатай
байсан.

Тестийн тоо, assertion-ийн нарийвчлал,
зааг утгын сонголт, шинж чанарын хүч зэрэг нь
mutation score-д нөлөөлж болно.

Мэдэгдэж буй алдааг засварлах мутант strict xfail
тестийг XPASS болгох боломжтой тул ийм
тэмдэглэгээний нөлөөг мөн харгалзана.

Амьд үлдсэн мутантуудыг equivalent эсэхээр
тусад нь ангилаагүй учир тэдгээрийг бүгдийг
тестийн сул тал гэж шууд дүгнээгүй.

### G.4. Нотолгоо

- results/mutmut-pynguin.txt
- results/mutmut-hypothesis.txt
- results/mutmut-ai1.txt
- results/mutmut-ai2.txt
- results/mutmut-summary.txt

Эхний локал clone hard link үүсгэж чадаагүй
тул --no-hardlinks ашиглан дахин туршсан.
Амжилтгүй тохиргооны нотолгоог
results/mutmut-pynguin-setup-failure.txt
файлд хадгалсан.

## H. GitHub болон шинэ clone-ийн эцсийн шалгалт

GitHub repository:

https://github.com/iderbat273/lab13-autogen

Repository visibility: public.

GitHub-оос шинэ хавтаст clone хийсэн бөгөөд
шинээр venv үүсгэж requirements.txt дахь бүх
санг дахин суулгасан.

Шалгасан commit:

    fbd196e75e15f1bd18790691b804230dce73cb33

| Шалгуур | Үр дүн |
|---|---|
| Dependency check | No broken requirements found |
| calc.py SHA256 | OK |
| Нийт тест | 120 |
| Passed | 115 |
| Xfailed | 5 |
| Failed | 0 |
| Fresh clone exit code | 0 |

Хадгалсан coverage JSON болон mutation score
файлуудын хэмжилтийг дахин тулгаж шалгасан.

Нотолгоо: results/fresh-clone-check.txt

Эх код болон тестийг эцсийн нотолгооны
commit-д өөрчлөөгүй.
