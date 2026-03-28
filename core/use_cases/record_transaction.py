from core.domain.interfaces import ITransactionRepository
from core.domain.transaction import Transaction, TransactionType

class RecordTransactionUseCase:
    """
    Orchestrates the recording of a financial transaction.
    """
    def __init__(self, repository: ITransactionRepository):
        # DIP: We depend on the abstraction, not the concrete DB.
        self.repository = repository

    def execute(self, amount: float, currency: str, transaction_type: TransactionType, description: str = None) -> Transaction:
        # 1. Instantiate the Domain Entity (Pydantic handles pure validation)
        transaction = Transaction(
            amount=amount,
            currency=currency,
            transaction_type=transaction_type,
            description=description
        )

        # 2. Future Business Rules go here (e.g., checking if Expense exceeds Budget)

        # 3. Persist the data via the Port
        return self.repository.save(transaction)