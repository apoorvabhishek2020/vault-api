from sqlalchemy import Column, String, Float, DateTime
from core.infrastructure.database import Base

class TransactionORM(Base):
    """
    The Persistence Model. This strictly defines the SQL table structure.
    It contains absolutely no business logic.
    """
    __tablename__ = "transactions"

    # SQLite stores UUIDs as strings, so we define it as a String column
    id = Column(String, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    currency = Column(String(3), nullable=False)
    transaction_type = Column(String, nullable=False)
    description = Column(String, nullable=True)
    timestamp = Column(DateTime, nullable=False)