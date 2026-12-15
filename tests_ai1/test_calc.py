import pytest

import calc


@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (70, "C"),
        (80, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_mixed_grades():
    scores = [90, 80, 70, 60, 0]
    assert calc.gpa(scores) == pytest.approx(2.0)


def test_gpa_empty_scores():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        (3.8, 15, False, 100),
        (3.4, 12, False, 70),
        (3.0, 0, False, 50),
        (4.0, 20, True, 0),
    ],
)
def test_scholarship_rules(
    gpa_val, credits, has_violation, expected
):
    assert calc.scholarship(
        gpa_val, credits, has_violation
    ) == expected


def test_total_score_maximum():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_invalid_attendance():
    with pytest.raises(ValueError):
        calc.total_score(11, 0, 0, 0, 0)


@pytest.mark.xfail(
    strict=True,
    reason="Known bug: lab=41 is accepted despite maximum 40",
)
def test_total_score_lab_above_max():
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)
