from flask import g
from core.infrastructure.database import SessionLocal
from core.adapters.sql_repository import SqlAlchemyTransactionRepository
from core.use_cases.record_transaction import RecordTransactionUseCase
from core.use_cases.get_transactions import GetTransactionsUseCase

def get_repository():
    """Retrieves the repository using the current Flask request's DB session."""
    return SqlAlchemyTransactionRepository(session=g.db)

def get_record_use_case() -> RecordTransactionUseCase:
    return RecordTransactionUseCase(repository=get_repository())

def get_fetch_use_case() -> GetTransactionsUseCase:
    return GetTransactionsUseCase(repository=get_repository())