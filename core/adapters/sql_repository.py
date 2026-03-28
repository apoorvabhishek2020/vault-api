from typing import List, Optional
from uuid import UUID
from sqlalchemy.orm import Session
from core.domain.interfaces import ITransactionRepository
from core.domain.transaction import Transaction, TransactionType
from core.adapters.orm_models import TransactionORM

class SqlAlchemyTransactionRepository(ITransactionRepository):
    def __init__(self, session: Session):
        self.session = session

    def save(self, transaction: Transaction) -> Transaction:
        # 1. Map Domain Entity -> ORM Model
        orm_txn = TransactionORM(
            id=str(transaction.id),
            amount=transaction.amount,
            currency=transaction.currency,
            transaction_type=transaction.transaction_type.value, # Extract string from Enum
            description=transaction.description,
            timestamp=transaction.timestamp
        )

        # 2. Persist to DB
        self.session.add(orm_txn)
        self.session.commit()

        # Return the pure Domain Entity
        return transaction

    def get_by_id(self, transaction_id: UUID) -> Optional[Transaction]:
        orm_txn = self.session.query(TransactionORM).filter(TransactionORM.id == str(transaction_id)).first()
        if not orm_txn:
            return None
        return self._map_to_domain(orm_txn)

    def get_all(self) -> List[Transaction]:
        orm_txns = self.session.query(TransactionORM).all()
        return [self._map_to_domain(orm) for orm in orm_txns]

    def _map_to_domain(self, orm_txn: TransactionORM) -> Transaction:
        """Helper method to map ORM Model -> Domain Entity"""
        return Transaction(
            id=UUID(orm_txn.id),
            amount=orm_txn.amount,
            currency=orm_txn.currency,
            transaction_type=TransactionType(orm_txn.transaction_type),
            description=orm_txn.description,
            timestamp=orm_txn.timestamp
        )