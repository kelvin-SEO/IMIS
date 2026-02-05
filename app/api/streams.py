# app/api/stream.py
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from typing import List
from app.api.dependencies import get_current_user
from app.services import sessions, macro, probability
from app.db.session import get_db
from sqlalchemy.orm import Session
from app.db import models
import asyncio
import random

router = APIRouter()

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_personal_message(self, message: dict, websocket: WebSocket):
        await websocket.send_json(message)

    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            await connection.send_json(message)

manager = ConnectionManager()
@router.websocket("/ws/stream")
async def websocket_endpoint(websocket: WebSocket, user=Depends(get_current_user), db: Session = Depends(get_db)):
    await manager.connect(websocket)
    try:
        while True:
            # Simulate real-time data streaming
            data = {
                "symbol": "AAPL",
                "price": round(random.uniform(100, 200), 2),
                "volume": random.randint(1000, 10000)
            }
            await manager.send_personal_message(data, websocket)
            await asyncio.sleep(1)  # Simulate delay
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        print("Client disconnected")
    except Exception as e:
        manager.disconnect(websocket)
        print(f"Error: {e}")
        await manager.send_personal_message({"error": "Connection closed due to error."}, websocket)
        
@router.websocket("/ws/decisions")

async def websocket_endpoint(websocket: WebSocket, user=Depends(get_current_user), db: Session = Depends(get_db)):
    await manager.connect(websocket)
    try:
        while True:
            await asyncio.sleep(5)  # Push every 5 seconds
            # For demo: select random symbols
            symbols = ["EURUSD", "GBPUSD", "USDJPY", "NAS100"]
            for symbol in symbols:
                # Placeholder scores
                structure_score = random.uniform(0.4, 0.8)
                macro_score = random.uniform(0.3, 0.7)
                bias, confidence = probability.calibrated_probability(structure_score, macro_score)

                # Apply confidence decay
                confidence = max(confidence - 5, 50)  # Decays 5% per push, floor at 50%

                # Market session as regime
                regime = sessions.get_market_session()

                decision = models.Decision(
                    symbol=symbol,
                    bias=bias,
                    confidence=confidence,
                    regime=regime
                )
                db.add(decision)
                db.commit()

                # Send to client
                await manager.send_personal_message({
                    "symbol": symbol,
                    "bias": bias,
                    "confidence": confidence,
                    "regime": regime
                }, websocket)
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        print("Client disconnected")
    except Exception as e:
        manager.disconnect(websocket)
        print(f"Error: {e}")
        await manager.send_personal_message({"error": "Connection closed due to error."}, websocket)
        

        