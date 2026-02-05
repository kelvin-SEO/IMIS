# app/services/probability.py
from typing import Tuple

def calibrated_probability(structure_score: float, macro_score: float) -> Tuple[str, float]:
    """
    Placeholder function for probability calibration.
    Inputs:
        structure_score: float (0-1)
        macro_score: float (0-1)
    Returns:
        bias: 'Bullish' | 'Bearish' | 'Neutral'
        probability: 50-90%
    """
    combined = (structure_score + macro_score) / 2

    if combined > 0.66:
        bias = "Bullish"
    elif combined < 0.33:
        bias = "Bearish"
    else:
        bias = "Neutral"

    # Probability mapped to 50-90%
    probability = 50 + combined * 40
    return bias, round(probability, 2)
def adjust_probability_for_regime(bias: str, base_prob: float, regime: str) -> float:
    """Adjusts the base probability based on the current market regime."""
    adjustment = 0.0
    if regime == "Trend Expansion":
        if bias == "Bullish":
            adjustment = 0.1
        elif bias == "Bearish":
            adjustment = -0.1
    elif regime == "Mean Reversion":
        if bias == "Bullish":
            adjustment = -0.05
        elif bias == "Bearish":
            adjustment = 0.05
    elif regime == "News Volatility":
        adjustment = -0.1  # General reduction in confidence

    adjusted_prob = base_prob * (1 + adjustment)
    return round(max(50, min(90, adjusted_prob)), 2)
def final_probability(symbol: str, structure_score: float, macro_score: float, regime: str) -> Tuple[str, float]:
    """
    Computes the final bias and probability for a trading decision.
    """
    bias, base_prob = calibrated_probability(structure_score, macro_score)
    final_prob = adjust_probability_for_regime(bias, base_prob, regime)
    return bias, final_prob
