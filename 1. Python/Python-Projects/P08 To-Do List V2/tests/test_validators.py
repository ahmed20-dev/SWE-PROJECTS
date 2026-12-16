
import pytest
from app.validator import Validator


@pytest.mark.parametrize("invalid_id", [
    "abc",
    0,
    -5,
    None,
    True
])
def test_validate_invalid_id(invalid_id):

    # ARRANGE
    validator = Validator([])

    # ACT + ASSERT
    with pytest.raises(ValueError):
        validator.validate_id(invalid_id)



@pytest.mark.parametrize("invalid_priority", [
    "urgent",
    "unknown",
    "",
    None,
    "HIGH"
])
def test_validate_invalid_priority(invalid_priority):

    # ARRANGE
    validator = Validator([])

    # ACT + ASSERT
    with pytest.raises(ValueError):
        validator.validate_priority(invalid_priority)


@pytest.mark.parametrize("priority", [
    "low",
    "medium",
    "high"
])
def test_validate_valid_priority(priority):

    validator = Validator([])

    result = validator.validate_priority(priority)

    assert result is None



