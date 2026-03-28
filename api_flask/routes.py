from flask import Blueprint, request, jsonify, current_app
from pydantic import BaseModel, ValidationError
from core.domain.transaction import TransactionType

# Create a Blueprint (Flask's version of an APIRouter)
transactions_bp = Blueprint("transactions", __name__, url_prefix="/transactions")

# The DTO
class CreateTransactionRequest(BaseModel):
    amount: float
    currency: str = "USD"
    transaction_type: TransactionType
    description: str | None = None

@transactions_bp.route("/", methods=["POST"])
def create_transaction():
    # 1. Manual DI: Check if testing overrides are injected into app config
    use_case = current_app.config.get("RECORD_USE_CASE")
    if not use_case:
        from api_flask.dependencies import get_record_use_case
        use_case = get_record_use_case()

    try:
        # 2. Parse and Validate incoming JSON using Pydantic
        payload = request.get_json()
        dto = CreateTransactionRequest(**payload)

        # 3. Execute Core Logic
        result = use_case.execute(
            amount=dto.amount,
            currency=dto.currency,
            transaction_type=dto.transaction_type,
            description=dto.description
        )

        # 4. Serialize back to JSON (using Pydantic's model_dump)
        # Flask's jsonify requires a dict, not a Pydantic object
        # We parse the UUID to a string so JSON doesn't crash
        return jsonify({**result.model_dump(mode='json')}), 201

    except ValidationError as e:
        # Pydantic validation failed (e.g., string instead of float)
        return jsonify({"error": "Invalid data shape", "details": e.errors()}), 422

    except ValueError as e:
        # Core Domain validation failed (e.g., negative amount)
        return jsonify({"error": str(e)}), 400