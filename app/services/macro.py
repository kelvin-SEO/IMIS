# app/services/macro.py
from datetime import datetime
from typing import List, Dict

# Example placeholder events
MACRO_EVENTS = [
    {"symbol": "EURUSD", "event": "CPI Release", "impact": "High", "datetime": "2026-02-15T12:30:00Z"},
    {"symbol": "USDJPY", "event": "FOMC Rate Decision", "impact": "High", "datetime": "2026-02-20T14:00:00Z"},
]

def get_macro_events(symbol: str, now: datetime = None) -> List[Dict]:
    """
    Returns active or upcoming macro events for a symbol.
    """
    now = now or datetime.utcnow()
    relevant_events = []
    for e in MACRO_EVENTS:
        if e["symbol"].upper() == symbol.upper():
            event_time = datetime.fromisoformat(e["datetime"].replace("Z", "+00:00"))
            if event_time >= now:
                relevant_events.append(e)
    return relevant_events
def is_event_upcoming(symbol: str, within_minutes: int = 60, now: datetime = None) -> bool:
    """
    Checks if a macro event is upcoming for a symbol within a specified time window.
    """
    now = now or datetime.utcnow()
    events = get_macro_events(symbol, now)
    for event in events:
        event_time = datetime.fromisoformat(event["datetime"].replace("Z", "+00:00"))
        if (event_time - now).total_seconds() <= within_minutes * 60:
            return True
    return False
def next_macro_event(symbol: str, now: datetime = None) -> Dict:
    """
    Returns the next macro event for a symbol.
    """
    now = now or datetime.utcnow()
    events = get_macro_events(symbol, now)
    if not events:
        return None
    return min(events, key=lambda e: datetime.fromisoformat(e["datetime"].replace("Z", "+00:00")))
def summarize_macro_events(symbol: str, now: datetime = None) -> str:
    """