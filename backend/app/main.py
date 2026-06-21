from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import Base, engine, SessionLocal
from app.models.product import Product
from app.models.order import Order, OrderItem
from app.routers import products, orders

app = FastAPI(title='Ramezani V6 Store API')
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

Base.metadata.create_all(bind=engine)

@app.on_event('startup')
def seed():
    db = SessionLocal()
    if db.query(Product).count() == 0:
        items = [
            Product(name='برنج هاشمی ممتاز', slug='hashemi-premium', description='برنج شمال درجه یک', price=125000, old_price=140000, stock=120, image_url='https://images.unsplash.com/photo-1542838132-92c53300491e', category='برنج ایرانی', weight='10kg', is_featured=True),
            Product(name='برنج طارم استخوانی', slug='tarom-oskhani', description='عطر و طعم اصیل', price=132000, old_price=150000, stock=80, image_url='https://images.unsplash.com/photo-1518569656558-1f25e69dfe27', category='برنج ایرانی', weight='10kg', is_featured=True),
            Product(name='برنج دم سیاه گیلان', slug='dam-siah-gilan', description='لوکس و خوش‌پخت', price=165000, old_price=180000, stock=45, image_url='https://images.unsplash.com/photo-1488477181946-6428a0291777', category='برنج لوکس', weight='5kg', is_featured=False),
        ]
        db.add_all(items)
        db.commit()
    db.close()

app.include_router(products.router)
app.include_router(orders.router)

@app.get('/')
def root():
    return {'message': 'Ramezani V6 Store API is running'}
