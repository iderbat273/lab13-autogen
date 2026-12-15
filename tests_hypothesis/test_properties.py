import pytest
from hypothesis import example, given, settings, strategies as st

import calc


def valid_number(limit):
    return st.one_of(
        st.integers(min_value=0, max_value=limit),
        st.floats(
            min_value=0,
            max_value=limit,
            allow_nan=False,
            allow_infinity=False,
        ),
    )


def below():
    return st.one_of(
        st.integers(min_value=-1000, max_value=-1),
        st.floats(
            min_value=-1000,
            max_value=0,
            exclude_max=True,
            allow_nan=False,
            allow_infinity=False,
        ),
    )


def above(limit):
    return st.one_of(
        st.integers(
            min_value=limit + 1,
            max_value=limit + 1000,
        ),
        st.floats(
            min_value=limit,
            max_value=limit + 1000,
            exclude_min=True,
            allow_nan=False,
            allow_infinity=False,
        ),
    )


SCORES = valid_number(100)

GPA_VALUES = st.one_of(
    st.sampled_from([0.0, 3.0, 3.4, 3.8, 4.0]),
    valid_number(4),
)

CREDITS = st.integers(min_value=0, max_value=60)

VALID_PARTS = st.tuples(
    valid_number(10),
    valid_number(40),
    valid_number(10),
    valid_number(10),
    valid_number(30),
)

GRADE_ORDER = {
    "F": 0,
    "D": 1,
    "C": 2,
    "B": 3,
    "A": 4,
}


# P1: Output set
@given(score=SCORES)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADE_ORDER


# P2: Monotonicity
@given(a=SCORES, b=SCORES)
def test_letter_grade_monotonic(a, b):
    low, high = sorted((a, b))
    assert GRADE_ORDER[calc.letter_grade(low)] <= \
        GRADE_ORDER[calc.letter_grade(high)]


# P3: Range invariant
@given(scores=st.lists(SCORES, min_size=1, max_size=30))
def test_gpa_in_valid_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# P4: Metamorphic relation
@given(scores=st.lists(SCORES, min_size=1, max_size=30))
def test_gpa_duplicate_metamorphic(scores):
    assert calc.gpa(scores + scores) == pytest.approx(
        calc.gpa(scores)
    )


# P5: Output set
@given(
    gpa_val=GPA_VALUES,
    credits=CREDITS,
    violation=st.booleans(),
)
def test_scholarship_in_valid_set(gpa_val, credits, violation):
    result = calc.scholarship(gpa_val, credits, violation)
    assert result in {0, 50, 70, 100}


# P6: Business rule invariant
@given(gpa_val=GPA_VALUES, credits=CREDITS)
def test_scholarship_violation_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


# P7: Range invariant
@given(parts=VALID_PARTS)
def test_total_score_in_valid_range(parts):
    assert 0 <= calc.total_score(*parts) <= 100


# P8: Monotonicity
@given(a=GPA_VALUES, b=GPA_VALUES, credits=CREDITS)
def test_scholarship_monotonic(a, b, credits):
    low, high = sorted((a, b))
    assert calc.scholarship(low, credits, False) <= \
        calc.scholarship(high, credits, False)


# P9: Error contract
@given(score=st.one_of(below(), above(100)))
def test_letter_grade_invalid_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# P10: Empty input error contract
def test_gpa_empty_scores():
    with pytest.raises(ValueError):
        calc.gpa([])


# P11: Invalid GPA error contract
@given(
    gpa_val=st.one_of(below(), above(4)),
    credits=CREDITS,
    violation=st.booleans(),
)
def test_scholarship_invalid_gpa(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, violation)


# P12: Invalid credits error contract
@given(
    gpa_val=GPA_VALUES,
    credits=st.integers(min_value=-1000, max_value=-1),
    violation=st.booleans(),
)
def test_scholarship_invalid_credits(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, violation)


# Replace exactly one field. All other fields stay valid.
def assert_invalid_field(valid, index, invalid):
    parts = list(valid)
    parts[index] = invalid

    with pytest.raises(ValueError):
        calc.total_score(*parts)


# Attendance: 0..10
@settings(max_examples=200, deadline=None)
@given(valid=VALID_PARTS, invalid=below())
def test_total_score_att_below(valid, invalid):
    assert_invalid_field(valid, 0, invalid)


@settings(max_examples=200, deadline=None)
@given(valid=VALID_PARTS, invalid=above(10))
def test_total_score_att_above(valid, invalid):
    assert_invalid_field(valid, 0, invalid)


# Laboratory: 0..40
@settings(max_examples=200, deadline=None)
@given(valid=VALID_PARTS, invalid=below())
def test_total_score_lab_below(valid, invalid):
    assert_invalid_field(valid, 1, invalid)


@pytest.mark.xfail(
    strict=True,
    reason="Known bug: total_score accepts lab scores above 40",
)
@settings(max_examples=200, deadline=None)
@given(valid=VALID_PARTS, invalid=above(40))
@example(valid=(0, 0, 0, 0, 0), invalid=41)
def test_total_score_lab_above(valid, invalid):
    assert_invalid_field(valid, 1, invalid)


# Quiz 1: 0..10
@settings(max_examples=200, deadline=None)
@given(valid=VALID_PARTS, invalid=below())
def test_total_score_quiz1_below(valid, invalid):
    assert_invalid_field(valid, 2, invalid)


@settings(max_examples=200, deadline=None)
@given(valid=VALID_PARTS, invalid=above(10))
def test_total_score_quiz1_above(valid, invalid):
    assert_invalid_field(valid, 2, invalid)


# Quiz 2: 0..10
@settings(max_examples=200, deadline=None)
@given(valid=VALID_PARTS, invalid=below())
def test_total_score_quiz2_below(valid, invalid):
    assert_invalid_field(valid, 3, invalid)


@settings(max_examples=200, deadline=None)
@given(valid=VALID_PARTS, invalid=above(10))
def test_total_score_quiz2_above(valid, invalid):
    assert_invalid_field(valid, 3, invalid)


# Exam: 0..30
@settings(max_examples=200, deadline=None)
@given(valid=VALID_PARTS, invalid=below())
def test_total_score_exam_below(valid, invalid):
    assert_invalid_field(valid, 4, invalid)


@settings(max_examples=200, deadline=None)
@given(valid=VALID_PARTS, invalid=above(30))
def test_total_score_exam_above(valid, invalid):
    assert_invalid_field(valid, 4, invalid)
