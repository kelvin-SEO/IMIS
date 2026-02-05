from app.services.decay import apply_confidence_decay
from app.db.models import Decision
from fastapi import APIRouter, Depends
from app.api.dependencies import get_db, get_current_user
from app.schemas.decision import DecisionCreate

router = APIRouter()
@router.get("/{decision_id}")
def get_decision(decision_id: int, db=Depends(get_db)):
    decision = db.query(Decision).get(decision_id)

    live_confidence = apply_confidence_decay(
        decision.confidence,
        decision.created_at
    )

    return {
        "symbol": decision.symbol,
        "bias": decision.bias,
        "regime": decision.regime,
        "confidence": live_confidence,
        "created_at": decision.created_at,
        "expired": live_confidence < 0.15
    }
@router.post("/")
def create_decision(decision: DecisionCreate, db=Depends(get_db), current_user=Depends(get_current_user)):
    db_decision = Decision(
        symbol=decision.symbol,
        bias=decision.bias,
        confidence=decision.confidence,
        regime=decision.regime,
        explanation=decision.explanation
    )
    db.add(db_decision)
    db.commit()
    db.refresh(db_decision)
    return db_decision