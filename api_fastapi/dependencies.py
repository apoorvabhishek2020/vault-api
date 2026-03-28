from typing import Generator
from fastapi import Depends
from sqlalchemy.orm import Session

# 1. Import our Infrastructure and Adapters
from core.infrastructure.database import SessionLocal, engine, Base
from core.adapters.sql_repository import SqlAlchemyTransactionRepository

# 2. Import our Core Use Cases
from core.use_cases.record_transaction import RecordTransactionUseCase
from core.use_cases.get_transactions import GetTransactionsUseCase
from core.domain.interfaces import ITransactionRepository

# Create the SQLite tables automatically (This generates the vault.db file)
Base.metadata.create_all(bind=engine)

def get_db() -> Generator[Session, None, None]:
    """
    FastAPI Dependency: Yields a database session for a single HTTP request,
    ensuring it is safely closed afterward to prevent memory leaks.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_repository(db: Session = Depends(get_db)) -> ITransactionRepository:
    """
    The Factory: Instantiates the SQL Adapter with the current DB session.
    If we ever switch to PostgreSQL, we only change the import at the top of this file!
    """
    return SqlAlchemyTransactionRepository(session=db)

def get_transaction_use_case(
    repo: ITransactionRepository = Depends(get_repository)
) -> RecordTransactionUseCase:
    """Injects the SQL repository into the Write Use Case."""
    return RecordTransactionUseCase(repository=repo)

def get_fetch_transactions_use_case(
    repo: ITransactionRepository = Depends(get_repository)
) -> GetTransactionsUseCase:
    """Injects the SQL repository into the Read Use Case."""
    return GetTransactionsUseCase(repository=repo)