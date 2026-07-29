import pytest

from src.validation import validate_name


def test_validate_name_accepts_valid_name():
    assert validate_name("World") is None


@pytest.mark.parametrize("invalid_name", ["", "   ", None, 123])
def test_validate_name_raises_on_invalid_name(invalid_name):
    with pytest.raises(ValueError, match="name must be a non-empty string"):
        validate_name(invalid_name)
