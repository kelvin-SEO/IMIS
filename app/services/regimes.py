# app/services/regime.py
from typing import Literal, Dict, List
from datetime import datetime
from app.services.sessions import get_market_session
from app.services.macro import get_macro_events

RegimeType = Literal[
    "Trend Expansion",
    "Mean Reversion",
    "News Volatility",
    "Low Liquidity",
    "Inactive"
]

def determine_regime(
    symbol: str,
    structure_score: float,
    volatility_score: float,
    now: datetime | None = None
) -> RegimeType:
    """
    Determines the current market regime.
    
    Inputs:
    - structure_score: 0–1 (trend strength)
    - volatility_score: 0–1 (volatility intensity)
    
    Returns:
    - Regime label
    """

    session = get_market_session(now)
    macro_events = get_macro_events(symbol, now)

    # 1️⃣ Market closed or dead liquidity
    if session == "Closed":
        return "Inactive"

    if session == "Asia" and volatility_score < 0.3:
        return "Low Liquidity"

    # 2️⃣ Macro-driven volatility overrides everything
    if macro_events:
        for event in macro_events:
            if event.get("impact") == "High":
                return "News Volatility"

    # 3️⃣ Structural regimes
    if structure_score >= 0.65 and volatility_score >= 0.45:
        return "Trend Expansion"

    if structure_score <= 0.35 and volatility_score < 0.45:
        return "Mean Reversion"

    # 4️⃣ Default safe state
    return "Mean Reversion"
def summarize_regime(regime: RegimeType) -> str:
    """Returns a human-readable summary of the regime."""
    summaries = {
        "Trend Expansion": "Strong trend continuation expected.",
        "Mean Reversion": "Price is expected to revert to mean.",
        "News Volatility": "High volatility due to news events.",
        "Low Liquidity": "Trading volume is low, price may be volatile.",
        "Inactive": "Market is closed or inactive."
    }
    return summaries.get(regime, "Unknown regime.")
def regime_factors(regime: RegimeType) -> Dict[str, float]:
    """Returns key factors influencing the regime."""
    factors = {
        "Trend Expansion": {"structure_weight": 0.7, "volatility_weight": 0.3},
        "Mean Reversion": {"structure_weight": 0.4, "volatility_weight": 0.6},
        "News Volatility": {"structure_weight": 0.2, "volatility_weight": 0.8},
        "Low Liquidity": {"structure_weight": 0.5, "volatility_weight": 0.5},
        "Inactive": {"structure_weight": 0.0, "volatility_weight": 0.0}
    }
    return factors.get(regime, {"structure_weight": 0.0, "volatility_weight": 0.0})
def all_regimes() -> List[RegimeType]:
    """Returns a list of all possible regimes."""
    return [
        "Trend Expansion",
        "Mean Reversion",
        "News Volatility",
        "Low Liquidity",
        "Inactive"
    ]
