
import pytest
from age_checker import check_age


@pytest.mark.parametrize(
    "age, expected_result",
    [
        (0, False),
        (16, False),
        (17, False),
        (18, True),
        (25, True),
    ]
)
def test_check_age(age, expected_result):
    assert check_age(age) == expected_result


def test_check_age_with_text():
    with pytest.raises(TypeError):
        check_age("hello")

def test_check_age_with_negative_number():
    with pytest.raises(ValueError):
        check_age(-1)

def test_check_age_with_boolean():
    with pytest.raises(TypeError):
        check_age(True)