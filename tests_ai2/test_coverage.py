import pytest

from calc import scholarship, total_score


# --- scholarship: 70 / 50 / 0 шатлалын замууд ---
@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (3.4, 12, False, 70),   # 70-ын доод босго
        (3.79, 20, False, 70),  # 100-д хүрэхгүй gpa, кредит хангалттай
        (3.8, 14, False, 70),   # gpa>=3.8 боловч credits<15, 70-ын босгод хүрнэ
        (3.0, 0, False, 50),    # gpa>=3.0 доод босго, кредит хамаарахгүй
        (3.39, 20, False, 50),  # 70-ын gpa босгод хүрэхгүй
        (2.99, 20, False, 0),   # 3.0-аас доош
        (0, 0, False, 0),       # доод хязгаар
        (3.8, 15, True, 0),     # зөрчилтэй бол дээд gpa байсан ч 0
    ],
)
def test_scholarship_tiers_and_boundaries(gpa_val, credits, violation, expected):
    assert scholarship(gpa_val, credits, violation) == expected


# --- total_score: сорил болон шалгалтын алдааны замууд ---
@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (5, 20, 10.01, 5, 15),  # quiz1 дээд хязгаараас давсан
        (5, 20, -1, 5, 15),     # quiz1 сөрөг
        (5, 20, 5, 10.01, 15),  # quiz2 дээд хязгаараас давсан
        (5, 20, 5, -1, 15),     # quiz2 сөрөг
        (5, 20, 5, 5, 30.01),   # шалгалт дээд хязгаараас давсан
        (5, 20, 5, 5, -1),      # шалгалт сөрөг
        (-1, 20, 5, 5, 15),     # ирц сөрөг
        (5, -1, 5, 5, 15),      # лаб сөрөг
    ],
)
def test_total_score_invalid_components(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)


# --- total_score: зөв оролтын нийлбэр, үргэлж 0-100 дотор ---
@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (5, 20, 5, 5, 15, 50),
        (10, 40, 10, 10, 30, 100),
    ],
)
def test_total_score_valid_sums(att, lab, quiz1, quiz2, exam, expected):
    result = total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100
