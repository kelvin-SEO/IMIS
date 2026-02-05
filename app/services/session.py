# app/services/sessions.py
from datetime import datetime, time, timezone

def get_market_session(now: datetime = None) -> str:
    """
    Returns the active market session based on UTC time.
    Sessions:
        Asia: 00:00 - 09:00 UTC
        London: 08:00 - 17:00 UTC
        NY: 13:00 - 22:00 UTC
    Overlaps exist, returns the primary session.
    """
    now = now or datetime.utcnow()
    current_time = now.time()

    asia_start, asia_end = time(0, 0), time(9, 0)
    london_start, london_end = time(8, 0), time(17, 0)
    ny_start, ny_end = time(13, 0), time(22, 0)

    if asia_start <= current_time < asia_end:
        return "Asia"
    elif london_start <= current_time < london_end:
        return "London"
    elif ny_start <= current_time < ny_end:
        return "New York"
    else:
        return "Closed"
def is_market_open(now: datetime = None) -> bool:
    """
    Determines if the market is currently open based on UTC time.
    Market is considered open during any active session.
    """
    now = now or datetime.utcnow()
    current_time = now.time()

    asia_start, asia_end = time(0, 0), time(9, 0)
    london_start, london_end = time(8, 0), time(17, 0)
    ny_start, ny_end = time(13, 0), time(22, 0)

    return (asia_start <= current_time < asia_end or
            london_start <= current_time < london_end or
            ny_start <= current_time < ny_end)
def next_market_open(now: datetime = None) -> datetime:
    """
    Returns the next market open time in UTC.
    """
    now = now or datetime.utcnow()
    current_time = now.time()

    asia_start, asia_end = time(0, 0), time(9, 0)
    london_start, london_end = time(8, 0), time(17, 0)
    ny_start, ny_end = time(13, 0), time(22, 0)

    if current_time < asia_start:
        next_open = datetime.combine(now.date(), asia_start, tzinfo=timezone.utc)
    elif current_time < london_start:
        next_open = datetime.combine(now.date(), london_start, tzinfo=timezone.utc)
    elif current_time < ny_start:
        next_open = datetime.combine(now.date(), ny_start, tzinfo=timezone.utc)
    else:
        next_open = datetime.combine(now.date() + timedelta(days=1), asia_start, tzinfo=timezone.utc)

    return next_open