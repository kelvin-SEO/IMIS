# app/services/decay.py
from app.db.models import Decision
from datetime import datetime

def apply_confidence_decay(
    base_confidence: float,
    created_at: datetime,
    half_life_minutes: int = 120
) -> float:
    elapsed = (datetime.utcnow() - created_at).total_seconds() / 60
    decay_factor = 0.5 ** (elapsed / half_life_minutes)
    return round(base_confidence * decay_factor, 3)


def apply_confidence_decay(decision: Decision, minutes_passed: int) -> Decision:
    """
    Decay confidence by 0.5% per minute, minimum 50%.
    """
    decay_rate = 0.5  # percent per minute
    new_confidence = max(decision.confidence - decay_rate * minutes_passed, 50)
    decision.confidence = new_confidence
    return decision                     
