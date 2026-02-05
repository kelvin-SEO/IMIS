import stripe
from fastapi import APIRouter, Depends
from app.core.config import STRIPE_SECRET_KEY
from app.core.auth import generate_api_key
from app.db.models import User
from app.db.session import SessionLocal
from app.api.dependencies import get_current_user

stripe.api_key = STRIPE_SECRET_KEY
router = APIRouter()

@router.post("/create-checkout")
def create_checkout(price_id: str, user=Depends(get_current_user)):
    session = stripe.checkout.Session.create(
        customer_email=user.email,
        payment_method_types=["card"],
        line_items=[{"price": price_id, "quantity": 1}],
        mode="subscription",
        success_url="https://yourapp.com/success",
        cancel_url="https://yourapp.com/cancel",
    )
    return {"url": session.url}
