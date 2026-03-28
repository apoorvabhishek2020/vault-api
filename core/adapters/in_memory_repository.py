from typing import List, Optional
from uuid import UUID
from core.domain.interfaces import ITransactionRepository
from core.domain.transaction import Transaction

class InMemoryTransactionRepository(ITransactionRepository):
    """
    A concrete implementation of the Port used for local development and fast testing.
    Data is stored in memory and resets when the server restarts.
    """
    def __init__(self):
        self._storage = {}

    def save(self, transaction: Transaction) -> Transaction:
        self._storage[transaction.id] = transaction
        return transaction

    def get_by_id(self, transaction_id: UUID) -> Optional[Transaction]:
        return self._storage.get(transaction_id)

    def get_all(self) -> List[Transaction]:
        return list(self._storage.values())