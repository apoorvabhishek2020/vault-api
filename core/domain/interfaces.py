from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from core.domain.transaction import Transaction

class ITransactionRepository(ABC):
    """
    The Port: This contract dictates how the Application Core interacts
    with any data storage mechanism.
    """

    @abstractmethod
    def save(self, transaction: Transaction) -> Transaction:
        pass

    @abstractmethod
    def get_by_id(self, transaction_id: UUID) -> Optional[Transaction]:
        pass

    @abstractmethod
    def get_all(self) -> List[Transaction]:
        pass