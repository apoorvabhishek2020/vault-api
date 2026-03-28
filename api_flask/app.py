from flask import Flask, g
from api_flask.routes import transactions_bp
from core.infrastructure.database import SessionLocal, engine, Base

def create_app(mock_record_use_case=None):
    """Factory pattern to initialize the Flask application."""
    app = Flask(__name__)

    # Register Routes
    app.register_blueprint(transactions_bp)

    # Inject Mocks for Testing
    if mock_record_use_case:
        app.config["RECORD_USE_CASE"] = mock_record_use_case

    # Only create tables if we aren't running in test mode
    if not mock_record_use_case:
        Base.metadata.create_all(bind=engine)

    # Manage Database Sessions per request
    @app.before_request
    def before_request():
        g.db = SessionLocal()

    @app.teardown_request
    def teardown_request(exception=None):
        db = getattr(g, 'db', None)
        if db is not None:
            db.close()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)