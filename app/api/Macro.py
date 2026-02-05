import logging 
from fastapi import APIRouter 

router = APIRouter() 
logging.basicConfig(level=logging.INFO)

@router.get("/macro/data/{symbol}")
def macro_data(symbol: str):
    from app.services.macro import fetch_macro_data
    data = fetch_macro_data(symbol)
    return {"symbol": symbol.upper(), "macro_data": data}

@router.get("/calendar")
def macro_calendar():
    return [
        {
            "event": "US CPI",
            "impact": "High",
            "time": "2026-02-14T15:30:00Z"
        },
        {
            "event": "FOMC Minutes",
            "impact": "High",
            "time": "2026-02-16T19:00:00Z"
        }
    ]
@router.get("/macro/summary/{symbol}")
def macro_summary(symbol: str):
    from app.services.macro import summarize_macro_events
    summary = summarize_macro_events(symbol)
    return {"symbol": symbol.upper(), "summary": summary}

@router.get("/macro/next_event/{symbol}")
def next_macro_event(symbol: str):
    from app.services.macro import next_macro_event
    event = next_macro_event(symbol)
    if event:
        return {"symbol": symbol.upper(), "next_event": event}
    else:
        return {"symbol": symbol.upper(), "next_event": None}

@router.get("/macro/is_event_upcoming/{symbol}")
def is_event_upcoming(symbol: str, within_minutes: int = 60):
    from app.services.macro import is_event_upcoming
    upcoming = is_event_upcoming(symbol, within_minutes)
    return {"symbol": symbol.upper(), "is_event_upcoming": upcoming}

@router.get("/macro/events/{symbol}")
def macro_events(symbol: str):
    from app.services.macro import get_macro_events
    events = get_macro_events(symbol)
    return {"symbol": symbol.upper(), "events": events}

def fetch_macro_data(symbol: str) -> dict:
    """
    Placeholder function to fetch macroeconomic data for a symbol.
    In a real implementation, this would call an external API.
    """
    logging.info(f"Fetching macro data for {symbol}")
    # Simulated data
    return {
        "upcoming_events": [
            {"event": "GDP Release", "impact": "Medium", "datetime": "2026-02-28T12:00:00Z"},
            {"event": "Unemployment Report", "impact": "High", "datetime": "2026-03-05T08:30:00Z"}
        ],
        "recent_events": [
            {"event": "CPI Release", "impact": "High", "datetime": "2026-02-15T12:30:00Z", "outcome": "Above Expectations"},
            {"event": "FOMC Rate Decision", "impact": "High", "datetime": "2026-02-20T14:00:00Z", "outcome": "No Change"}
        ]
    }