from uuid import uuid4
from fastapi.testclient import TestClient
from api_fastapi.main import app
from api_fastapi.dependencies import get_transaction_use_case, get_fetch_transactions_use_case
from core.domain.transaction import Transaction, TransactionType

# FastAPI provides a TestClient that acts like a browser/Postman
client = TestClient(app)

# 1. We create a Mock Use Case. We don't want to hit the real one.
class MockRecordTransactionUseCase:
    def execute(self, amount, currency, transaction_type, description):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        # Return a dummy domain entity to prove the route worked
        return Transaction(
            amount=amount,
            currency=currency,
            transaction_type=transaction_type,
            description=description
        )

# 2. We tell FastAPI: "When the route asks for the Use Case, give it our Mock instead."
def override_get_use_case():
    return MockRecordTransactionUseCase()

app.dependency_overrides[get_transaction_use_case] = override_get_use_case

# --- THE TESTS ---

def test_create_transaction_success_returns_200():
    # Arrange
    payload = {
        "amount": 150.0,
        "currency": "USD",
        "transaction_type": "EXPENSE",
        "description": "API Integration Test"
    }

    # Act
    response = client.post("/transactions/", json=payload)

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert data["amount"] == 150.0
    assert "id" in data  # Proves FastAPI correctly serialized our Domain Entity

def test_create_transaction_domain_error_returns_400():
    # Arrange: Send a mathematically invalid amount
    payload = {
        "amount": -50.0,
        "currency": "USD",
        "transaction_type": "EXPENSE"
    }

    # Act
    response = client.post("/transactions/", json=payload)

    # Assert: Prove that our router caught the ValueError and translated it
    assert response.status_code == 400
    assert response.json()["detail"] == "Amount must be positive"

def test_create_transaction_invalid_json_returns_422():
    # Arrange: Send a string instead of a float (Testing FastAPI's Pydantic layer)
    payload = {
        "amount": "not-a-number",
        "currency": "USD",
        "transaction_type": "EXPENSE"
    }

    # Act
    response = client.post("/transactions/", json=payload)

    # Assert: 422 Unprocessable Entity is FastAPI's default validation error
    assert response.status_code == 422

from uuid import UUID
# A deterministic, hardcoded UUID for our tests
MOCK_TXN_ID = UUID("12345678-1234-5678-1234-567812345678")


class MockGetTransactionsUseCase:
    def __init__(self):
        self.dummy_txn = Transaction(
            id=MOCK_TXN_ID,
            amount=99.99,
            currency="USD",
            transaction_type=TransactionType.INCOME,
            description="Mock Salary"
        )

    def execute(self):
        return [self.dummy_txn]

    def execute_by_id(self, transaction_id):
        # If the ID is valid, return the dummy. Otherwise, None.
        if str(transaction_id) == str(self.dummy_txn.id):
            return self.dummy_txn
        return None

def override_get_fetch_use_case():
    return MockGetTransactionsUseCase()

# Register the new override
app.dependency_overrides[get_fetch_transactions_use_case] = override_get_fetch_use_case

def test_get_all_transactions_returns_200():
    # Act
    response = client.get("/transactions/")

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["amount"] == 99.99

def test_get_transaction_by_id_returns_200():

    # Act
    response = client.get(f"/transactions/{MOCK_TXN_ID}")

    # Assert
    assert response.status_code == 200
    assert response.json()["amount"] == 99.99

def test_get_transaction_by_invalid_id_returns_404():
    # Arrange: Use a random UUID that won't match our mock
    random_id = uuid4()

    # Act
    response = client.get(f"/transactions/{random_id}")

    # Assert: FastAPI should catch the None return and raise a 404
    assert response.status_code == 404
    assert response.json()["detail"] == "Transaction not found"