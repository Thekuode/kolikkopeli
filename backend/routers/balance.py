from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from db.database import get_db
from db.models import User

router = APIRouter()


class DepositRequest(BaseModel):
    amount: float = Field(..., gt=0)


@router.get("/balance")
def get_balance(db: Session = Depends(get_db), user_name: str = "player1"):
    user = db.query(User).filter_by(name=user_name).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"User '{user_name}' not found")
    return {
        "user": user.name,
        "balance": user.balance,
    }


@router.post("/deposit")
def deposit(
    body: DepositRequest,
    db: Session = Depends(get_db),
    user_name: str = "player1",
):
    user = db.query(User).filter_by(name=user_name).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"User '{user_name}' not found")

    first_deposit = user.deposit_count == 0
    user.balance = user.balance + body.amount
    user.deposit_count = user.deposit_count + 1
    if first_deposit:
        user.spin_count = 0
    
    db.commit()
    db.refresh(user)

    return {
        "user": user.name,
        "balance": user.balance,
    }
