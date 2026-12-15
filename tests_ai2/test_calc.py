import pytest

from calc import gpa, letter_grade, scholarship, total_score


# --- letter_grade: 5 зөв + 2 алдаа ---
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (90, "A"),
        (89.99, "B"),
        (60, "D"),
        (59.99, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# --- gpa: 2 зөв + 1 алдаа ---
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([90, 80, 70, 60, 50], 2.0),  # A,B,C,D,F -> (4+3+2+1+0)/5
        ([95], 4.0),
    ],
)
def test_gpa_average(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        gpa([])


# --- scholarship: 3 зөв + 2 алдаа ---
@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (3.8, 15, False, 100),
        (3.4, 11, False, 50),   # 70-ын кредитийн босгод хүрэхгүй, gpa>=3.0 -> 50
        (4.0, 20, True, 0),     # зөрчилтэй бол 0
    ],
)
def test_scholarship_amounts(gpa_val, credits, violation, expected):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize("gpa_val, credits", [(4.01, 15), (3.0, -1)])
def test_scholarship_invalid_input(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# --- total_score: 1 зөв + 2 алдаа ---
def test_total_score_max_is_100():
    assert total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        pytest.param(
            10, 41, 10, 10, 30,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Known bug: lab=41 is accepted",
            ),
        ),  # лаб 0-40 хязгаараас давсан
        (11, 40, 10, 10, 30),  # ирц 0-10 хязгаараас давсан
    ],
)
def test_total_score_out_of_range(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)
