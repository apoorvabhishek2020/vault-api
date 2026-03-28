import pytest
from uuid import UUID
from api_flask.app import create_app
from core.domain.transaction import Transaction, TransactionType

MOCK_TXN_ID = UUID("12345678-1234-5678-1234-567812345678")

# 1. The Mock Use Case
class MockRecordTransactionUseCase:
    def execute(self, amount, currency, transaction_type, description):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        return Transaction(
            id=MOCK_TXN_ID, amount=amount, currency=currency,
            transaction_type=transaction_type, description=description
        )

# 2. Flask Test Setup using Pytest Fixtures
@pytest.fixture
def client():
    # We pass the mock into our app factory
    app = create_app(mock_record_use_case=MockRecordTransactionUseCase())
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

# 3. The Tests
def test_create_transaction_success_returns_201(client):
    payload = {
        "amount": 200.0,
        "currency": "USD",
        "transaction_type": "INCOME",
        "description": "Flask Test"
    }
    response = client.post("/transactions/", json=payload)

    assert response.status_code == 201
    assert response.json["amount"] == 200.0

def test_create_transaction_domain_error_returns_400(client):
    payload = {"amount": -50.0, "currency": "USD", "transaction_type": "EXPENSE"}
    response = client.post("/transactions/", json=payload)

    assert response.status_code == 400
    assert "Amount must be positive" in response.json["error"]

def test_create_transaction_invalid_json_returns_422(client):
    payload = {"amount": "not-a-number", "currency": "USD", "transaction_type": "EXPENSE"}
    response = client.post("/transactions/", json=payload)

    assert response.status_code == 422