from typing import Annotated, List
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from core.domain.transaction import TransactionType, Transaction
from core.use_cases.record_transaction import RecordTransactionUseCase
from core.use_cases.get_transactions import GetTransactionsUseCase
from api_fastapi.dependencies import get_transaction_use_case, get_fetch_transactions_use_case

router = APIRouter(prefix="/transactions", tags=["Transactions"])

# The DTO: What we expect from the HTTP request body
class CreateTransactionRequest(BaseModel):
    amount: float
    currency: str = "USD"
    transaction_type: TransactionType
    description: str | None = None

@router.post("/", response_model=Transaction)
def record_transaction(
    request: CreateTransactionRequest,
    # Modern FastAPI Dependency Injection using Annotated
    use_case: Annotated[RecordTransactionUseCase, Depends(get_transaction_use_case)]
):
    try:
        # The Adapter's only job: pass data to the Core
        result = use_case.execute(
            amount=request.amount,
            currency=request.currency,
            transaction_type=request.transaction_type,
            description=request.description
        )
        return result

    except ValueError as e:
        # Map Core domain exceptions to HTTP responses
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[Transaction])
def get_all_transactions(
    use_case: Annotated[GetTransactionsUseCase, Depends(get_fetch_transactions_use_case)]
):
    """Fetch all transactions in the vault."""
    return use_case.execute()


@router.get("/{transaction_id}", response_model=Transaction)
def get_transaction_by_id(
    transaction_id: UUID,
    use_case: Annotated[GetTransactionsUseCase, Depends(get_fetch_transactions_use_case)]
):
    """Fetch a specific transaction by its UUID."""
    result = use_case.execute_by_id(transaction_id)
    if not result:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return result