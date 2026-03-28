import pytest
from core.domain.transaction import TransactionType
from core.adapters.in_memory_repository import InMemoryTransactionRepository
from core.use_cases.record_transaction import RecordTransactionUseCase

def test_record_transaction_successfully():
    # Arrange: Inject the fake repository into the Use Case
    repo = InMemoryTransactionRepository()
    use_case = RecordTransactionUseCase(repository=repo)

    # Act: Execute the workflow
    result = use_case.execute(
        amount=150.0,
        currency="USD",
        transaction_type=TransactionType.EXPENSE,
        description="Server Hosting"
    )

    # Assert: Ensure it was created AND saved correctly
    assert result.amount == 150.0
    assert result.transaction_type == TransactionType.EXPENSE

    # Verify the Port was actually called
    saved_txn = repo.get_by_id(result.id)
    assert saved_txn is not None
    assert saved_txn.amount == 150.0