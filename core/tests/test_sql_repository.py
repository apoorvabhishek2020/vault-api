import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# We will build these next!
from core.infrastructure.database import Base
from core.adapters.sql_repository import SqlAlchemyTransactionRepository
from core.domain.transaction import Transaction, TransactionType

# 1. Setup a fresh, in-memory SQLite database for testing
@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()

def test_sql_repository_can_save_and_retrieve_transaction(db_session):
    # Arrange
    repo = SqlAlchemyTransactionRepository(session=db_session)
    domain_txn = Transaction(
        amount=250.0,
        currency="USD",
        transaction_type=TransactionType.INCOME,
        description="Consulting Gig"
    )

    # Act
    repo.save(domain_txn)
    fetched_txn = repo.get_by_id(domain_txn.id)

    # Assert
    assert fetched_txn is not None
    assert fetched_txn.amount == 250.0
    assert fetched_txn.transaction_type == TransactionType.INCOME
    assert fetched_txn.id == domain_txn.id