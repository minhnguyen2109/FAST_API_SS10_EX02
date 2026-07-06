from fastapi import FastAPI
from database import Base, engine, SessionLocal
from schema import OrderResponse
from service import get_order_by_id

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/orders/{order_id}", response_model=OrderResponse)
def get_order_detail(order_id: int):
    db = SessionLocal()

    try:
        return get_order_by_id(db, order_id)

    finally:
        db.close()