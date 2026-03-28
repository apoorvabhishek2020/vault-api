import pytest
from pydantic import ValidationError
from core.domain.transaction import Transaction, TransactionType

def test_create_valid_expense_transaction():
    # Arrange & Act
    txn = Transaction(
        amount=50.0,
        currency="USD",
        transaction_type=TransactionType.EXPENSE,
        description="Coffee beans"
    )

    # Assert
    assert txn.amount == 50.0
    assert txn.transaction_type == TransactionType.EXPENSE
    assert txn.id is not None  # Should auto-generate if not provided

def test_transaction_amount_must_be_positive():
    # Arrange, Act, & Assert
    with pytest.raises(ValidationError) as exc_info:
        Transaction(
            amount=-10.0,
            currency="USD",
            transaction_type=TransactionType.EXPENSE
        )

    assert "Amount must be greater than zero" in str(exc_info.value)