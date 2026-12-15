#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.letter_grade(score=60)
    assert var_0 == "D"


@pytest.mark.xfail(strict=True)
def test_1():
    calc_.gpa(scores=True)


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x88\xa0 K\xa4s\x11\xfd9-(\xf5\xdd\xaa\xe3\xecW")


def test_3():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-196.56,
            lab=None,
            quiz1={"Ирц 0-10 хооронд": -1849.4, "D": 2},
            quiz2="8TCXn,",
            exam=b"\x166\x06\xda6\x8a~_\x0eHR\x03\x8d{\xa1",
        )


def test_4():
    var_24 = 0
    var_60 = calc_.scholarship(gpa_val=True, credits=True, has_violation=var_24)
    assert var_60 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_60)


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x00S\xd3\xb9\xe2p\x86X\x81W\x80\t\x060\xdf|\x0f")


def test_6():
    var_24 = 7
    var_67 = calc_.scholarship(gpa_val=True, credits=True, has_violation=var_24)
    assert var_67 == 0
    var_68 = calc_.total_score(
        att=var_67, lab=var_67, quiz1=var_24, quiz2=var_24, exam=var_24
    )
    assert var_68 == 21


def test_7():
    var_0 = calc_.letter_grade(score=60)
    assert var_0 == "D"
    var_23 = set
    with pytest.raises(ValueError):
        calc_.total_score(att=3764.91, lab=var_0, quiz1="C:C", quiz2=(), exam=var_23)


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"a\xbf\xd1\x0e")


def test_9():
    var_24 = 0
    var_75 = calc_.scholarship(gpa_val=3.4, credits=var_24, has_violation=var_24)
    assert var_75 == 50


def test_10():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=3658, credits=3.4, has_violation="&)Fc$b!j")


def test_11():
    var_24 = 0
    var_60 = calc_.scholarship(gpa_val=True, credits=True, has_violation=var_24)
    assert var_60 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores={-1366.17})


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1347.04,
            credits=complex,
            has_violation=[True, "1C:)C8vi8TiY<ELO\n@"],
        )


def test_13():
    var_24 = lambda *args, **kwargs: ";K/+Q?CnLh ^N9u"
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=500.38, quiz1=var_24, quiz2=var_24, exam=2711)


def test_14():
    var_24 = lambda *args, **kwargs: ";K/+Q?CnLh ^N9u"
    var_28 = calc_.scholarship(gpa_val=True, credits=True, has_violation=var_24)
    assert var_28 == 0


@pytest.mark.xfail(strict=True)
def test_15():
    var_17 = calc_.gpa(scores={3, False})
    assert var_17 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_18 = dict
    calc_.total_score(
        att=var_17, lab="Лаб 0-40 хооронд", quiz1=var_17, quiz2=var_18, exam=None
    )


def test_16():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=0,
            credits=-1,
            has_violation='FCБуруу оролтC\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\nCC',
        )


def test_17():
    var_24 = 662
    var_28 = calc_.scholarship(gpa_val=True, credits=True, has_violation=var_24)
    assert var_28 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_28, lab=var_28, quiz1=var_24, quiz2=var_24, exam=var_24
        )


def test_18():
    var_24 = -361
    var_28 = calc_.scholarship(gpa_val=True, credits=True, has_violation=var_24)
    assert var_28 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_28, lab=var_28, quiz1=var_24, quiz2=var_24, exam=var_24
        )


def test_19():
    var_24 = 0
    var_60 = calc_.scholarship(gpa_val=True, credits=True, has_violation=var_24)
    assert var_60 == 0


def test_20():
    var_24 = -11
    var_75 = calc_.scholarship(gpa_val=True, credits=True, has_violation=var_24)
    assert var_75 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_75, lab=var_24, quiz1=True, quiz2=var_75, exam=var_24)


def test_21():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"I\xc3\x99*\xf9\x9e\x89\xbcCK\xc9\x8apEB")


def test_22():
    var_24 = 0
    var_67 = calc_.scholarship(gpa_val=True, credits=True, has_violation=var_24)
    assert var_67 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_24, lab=var_24, quiz1=var_67, quiz2=-449.35, exam=var_67
        )


def test_23():
    var_24 = 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_24, lab=False, quiz1=var_24, quiz2=var_24, exam=-2076.49
        )


def test_24():
    var_24 = 33
    var_74 = calc_.scholarship(gpa_val=True, credits=True, has_violation=var_24)
    assert var_74 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_74, lab=var_24, quiz1=True, quiz2=var_74, exam=var_24)


def test_25():
    var_24 = 10
    var_94 = calc_.scholarship(gpa_val=True, credits=True, has_violation=var_24)
    assert var_94 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_94, lab=var_94, quiz1=False, quiz2=973.41, exam=var_24
        )


def test_26():
    var_24 = 4
    var_134 = calc_.scholarship(gpa_val=var_24, credits=var_24, has_violation=None)
    assert var_134 == 50


def test_27():
    var_24 = 4
    var_141 = calc_.scholarship(gpa_val=var_24, credits=var_24, has_violation=None)
    assert var_141 == 50
    var_142 = calc_.scholarship(gpa_val=var_24, credits=var_141, has_violation=set())
    assert var_142 == 100
