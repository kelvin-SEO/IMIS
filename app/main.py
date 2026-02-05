# app/main.py
from fastapi import FastAPI
import asyncio 
from app.api import auth, users, intelligence, stream
from app.api.services.invalidation import invalidate_stale_decisions
from app.db.session import SessionLocal
from app.api import intelligence, decisions, macro, billing, webhooks
app = FastAPI(title="IMIS – Market Intelligence API")

# Include your routers
app.include_router(intelligence.router, prefix="/intelligence")
app.include_router(decisions.router, prefix="/decisions")
app.include_router(macro.router, prefix="/macro")
app.include_router(billing.router, prefix="/billing")
app.include_router(webhooks.router, prefix="/webhooks")
app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(stream.router, prefix="/api", tags=["Streaming"])
# Background task for decision invalidation
@app.on_event("startup")
async def start_invalidation_loop():
    async def loop():
        while True:
            db = SessionLocal()
            try:
                invalidate_stale_decisions(db)
            finally:
                db.close()
            await asyncio.sleep(300)  # every 5 minutes
    asyncio.create_task(loop())
