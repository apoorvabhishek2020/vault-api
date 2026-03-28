from fastapi import FastAPI
from api_fastapi.routers import transactions

app = FastAPI(
    title="Vault-API",
    description="High-Performance Financial Engine via Hexagonal Architecture",
    version="1.0.0"
)

# Register our Adapters
app.include_router(transactions.router)