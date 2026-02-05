# app/services/invalidation.py
from app.db.session import SessionLocal
from app.db.models import Decision
from datetime import datetime, timedelta

def invalidate_stale_decisions(db: SessionLocal, stale_minutes: int = 60):
    threshold = datetime.utcnow() - timedelta(minutes=stale_minutes)
    stale_decisions = db.query(Decision).filter(Decision.created_at < threshold).all()
    for d in stale_decisions:
        d.bias = "Neutral"
        d.confidence = 50
        d.regime = "Inactive"
    db.commit()
    return len(stale_decisions)
    