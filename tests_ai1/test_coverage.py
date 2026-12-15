import pytest

import calc


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (4.01, 15),
        (3.8, -1),
    ],
)
def test_scholarship_invalid_input(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (3.8, 14, 70),
        (3.4, 11, 50),
        (2.99, 15, 0),
    ],
)
def test_scholarship_tier_fallback(
    gpa_val, credits, expected
):
    assert calc.scholarship(
        gpa_val, credits, False
    ) == expected


@pytest.mark.parametrize(
    "parts",
    [
        (-1, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 100, 0, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ],
    ids=[
        "att-below",
        "lab-below",
        "lab-far-above",
        "quiz1-below",
        "quiz1-above",
        "quiz2-below",
        "quiz2-above",
        "exam-below",
        "exam-above",
    ],
)
def test_total_score_invalid_fields(parts):
    with pytest.raises(ValueError):
        calc.total_score(*parts)
