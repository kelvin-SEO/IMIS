from fastapi import APIRouter, Request
import stripe
from app.core.config import STRIPE_WEBHOOK_SECRET
from app.core.auth import generate_api_key
from app.db.session import SessionLocal
from app.db.models import User

router = APIRouter()
stripe.api_key = STRIPE_SECRET_KEY

@router.post("/stripe")
async def stripe_webhook(request: Request):
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, STRIPE_WEBHOOK_SECRET
        )
    except Exception as e:
        return {"status": "error", "message": str(e)}

    db = SessionLocal()

    # ✅ Subscription completed
    if event["type"] == "checkout.session.completed":
        session_data = event["data"]["object"]
        email = session_data["customer_email"]
        price_id = session_data["display_items"][0]["price"]["id"]

        user = db.query(User).filter(User.email == email).first()
        if not user:
            db.close()
            return {"status": "error", "message": "User not found"}

        # Map Stripe price → platform tier
        if price_id == "price_1ProXYZ":
            tier = "professional"
            usage_limit = 2000
        elif price_id == "price_1InstXYZ":
            tier = "institutional"
            usage_limit = 10000
        else:
            tier = "analyst"
            usage_limit = 500

        # Update user role
        user.role = tier

        # Generate API key for eligible tiers
        if tier in ["professional", "institutional"]:
            key = generate_api_key(user.id, tier, usage_limit)
            # Optionally, email API key to user here

        db.commit()
    db.close()
    return {"status": "ok"}
