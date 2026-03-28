from uuid import uuid4
from core.adapters.in_memory_repository import InMemoryTransactionRepository
from core.domain.transaction import Transaction, TransactionType
from core.use_cases.get_transactions import GetTransactionsUseCase

def test_get_all_transactions_returns_list():
    # Arrange
    repo = InMemoryTransactionRepository()
    use_case = GetTransactionsUseCase(repository=repo)

    # Pre-populate the fake database
    txn1 = Transaction(amount=10.0, currency="USD", transaction_type=TransactionType.EXPENSE)
    txn2 = Transaction(amount=50.0, currency="USD", transaction_type=TransactionType.INCOME)
    repo.save(txn1)
    repo.save(txn2)

    # Act
    results = use_case.execute()

    # Assert
    assert len(results) == 2
    assert results[0].amount == 10.0

def test_get_transaction_by_id_returns_entity():
    # Arrange
    repo = InMemoryTransactionRepository()
    use_case = GetTransactionsUseCase(repository=repo)

    txn = Transaction(amount=100.0, currency="USD", transaction_type=TransactionType.EXPENSE)
    repo.save(txn)

    # Act
    result = use_case.execute_by_id(txn.id)

    # Assert
    assert result is not None
    assert result.id == txn.id

def test_get_transaction_by_invalid_id_returns_none():
    repo = InMemoryTransactionRepository()
    use_case = GetTransactionsUseCase(repository=repo)

    result = use_case.execute_by_id(uuid4())
    assert result is None