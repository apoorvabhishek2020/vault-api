from core.adapters.in_memory_repository import InMemoryTransactionRepository
from core.use_cases.get_transactions import GetTransactionsUseCase
from core.use_cases.record_transaction import RecordTransactionUseCase

# Singleton instance for local development persistence
_repository = InMemoryTransactionRepository()

def get_transaction_use_case() -> RecordTransactionUseCase:
    """
    Injects the configured transaction repository into the Record Use Case.

    Returns:
        RecordTransactionUseCase: The use case configured for write operations.
    """
    return RecordTransactionUseCase(repository=_repository)

def get_fetch_transactions_use_case() -> GetTransactionsUseCase:
    """
    Injects the configured transaction repository into the Get Use Case.

    Returns:
        GetTransactionsUseCase: The use case configured for read operations.
    """
    return GetTransactionsUseCase(repository=_repository)