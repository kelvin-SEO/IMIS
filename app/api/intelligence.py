from app.services.explainability import build_explanation
from app.services.regime import determine_regime
from fastapi import APIRouter, Depends
from app.core.dependencies import api_key_header

router = APIRouter()

@router.get("/secure-decisions")
def get_secure_decisions(api_key=Depends(api_key_header)):
    # Fetch only for authorized tier
    if api_key.tier not in ["professional", "institutional"]:
        return {"error": "Upgrade your plan to access this endpoint"}
    
    # Pull live decisions
    return {"decisions": fetch_decisions_for_tier(api_key.tier)}

@router.get("/decisions/{symbol}")
def get_decision(symbol: str):
    from app.db import models
    from app.services.probability import calculate_bias_confidence

    bias, confidence = calculate_bias_confidence(symbol)
    
# inside get_decision()

structure_score = 0.6
macro_score = 0.7

current_regime = determine_regime(
    symbol=symbol,
    structure_score=structure_score,
    volatility_score=macro_score
)

explanation = build_explanation(
    symbol=symbol,
    structure_score=structure_score,
    macro_score=macro_score,
    regime=current_regime
)

decision = models.Decision(
    symbol=symbol.upper(),
    bias=bias,
    confidence=confidence,
    regime=current_regime,
    explanation=explanation
)
return decision