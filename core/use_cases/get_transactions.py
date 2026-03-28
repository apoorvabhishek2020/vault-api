from typing import List, Optional
from uuid import UUID
from core.domain.interfaces import ITransactionRepository
from core.domain.transaction import Transaction

class GetTransactionsUseCase:
    """
    Orchestrates the retrieval of financial transactions.
    """
    def __init__(self, repository: ITransactionRepository):
        self.repository = repository

    def execute(self) -> List[Transaction]:
        # In a real app, this is where you'd add pagination or filtering logic!
        return self.repository.get_all()

    def execute_by_id(self, transaction_id: UUID) -> Optional[Transaction]:
        return self.repository.get_by_id(transaction_id)