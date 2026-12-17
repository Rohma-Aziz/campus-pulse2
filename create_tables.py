from app import create_app, db
from app import models  # makes sure all models are loaded

app = create_app()
with app.app_context():
    db.create_all()
    print("Tables created.")