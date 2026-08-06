import pytest

from app.exceptions import InvalidCustomerError
from app.validators import validate_customer_name

def test_validate_customer_name_removes_whitespace_and_validates_length():
    result = validate_customer_name("  John Doe  ")
    assert result == "John Doe"


def test_validate_customer_name_rejects_short_names():
    with pytest.raises(InvalidCustomerError, match="Customer name must be at least 3 characters long."):
        validate_customer_name("Jo")