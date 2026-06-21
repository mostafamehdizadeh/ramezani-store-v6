from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.order import Order, OrderItem
from app.schemas.order import OrderCreate, OrderOut

router = APIRouter(prefix='/orders', tags=['orders'])

@router.get('', response_model=list[OrderOut])
def list_orders(db: Session = Depends(get_db)):
    return db.query(Order).order_by(Order.id.desc()).all()

@router.post('', response_model=OrderOut)
def create_order(payload: OrderCreate, db: Session = Depends(get_db)):
    total = sum(i.quantity * i.price for i in payload.items)
    order = Order(full_name=payload.full_name, phone=payload.phone, address=payload.address, city=payload.city, total_amount=total)
    db.add(order)
    db.flush()
    for item in payload.items:
        db.add(OrderItem(order_id=order.id, product_name=item.product_name, quantity=item.quantity, price=item.price))
    db.commit()
    db.refresh(order)
    return order
