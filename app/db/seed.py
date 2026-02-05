# seed.py
from app.db.session import SessionLocal
from app.db import models
from app.core.security import hash_password

db = SessionLocal()

users = [
    ("admin", "admin123", "institutional"),
    ("analyst1", "test123", "analyst"),
    ("pro1", "test123", "professional"),
]

for username, password, role in users:
    if not db.query(models.User).filter_by(username=username).first():
        db.add(models.User(
            username=username,
            hashed_password=hash_password(password),
            role=role
        ))

db.commit()
db.close()

print("Seed complete")
