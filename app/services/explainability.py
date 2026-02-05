from typing import Dict, List
from app.services.sessions import get_market_session
from app.services.macro import get_macro_events

def build_explanation(
    symbol: str,
    structure_score: float,
    macro_score: float,
    regime: str
) -> Dict:
    session = get_market_session()
    macro_events = get_macro_events(symbol)

    return {
        "session": session,
        "regime_reason": regime,
        "structure_score": round(structure_score, 2),
        "macro_score": round(macro_score, 2),
        "macro_events": [
            {
                "event": e["event"],
                "impact": e["impact"],
                "time": e["datetime"]
            }
            for e in macro_events
        ],
        "confidence_note": (
            "Confidence reduced due to macro uncertainty"
            if macro_events else
            "Confidence reflects structural participation"
        )
    }
    
def explain_decision(
    symbol: str,
    structure_score: float,
    macro_score: float,
    regime: str
) -> str:
    explanation = build_explanation(
        symbol,
        structure_score,
        macro_score,
        regime
    )

    lines = [
        f"Market Session: {explanation['session']}",
        f"Regime Determination: {explanation['regime_reason']}",
        f"Structure Score: {explanation['structure_score']}",
        f"Macro Score: {explanation['macro_score']}",
    ]

    if explanation["macro_events"]:
        lines.append("Active Macro Events:")
        for event in explanation["macro_events"]:
            lines.append(
                f" - {event['event']} (Impact: {event['impact']}, Time: {event['time']})"
            )
    else:
        lines.append("No significant macro events impacting the decision.")

    lines.append(f"Confidence Note: {explanation['confidence_note']}")

    return "\n".join(lines)

