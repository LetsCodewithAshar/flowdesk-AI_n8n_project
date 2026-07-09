from app.database import engine, Base

# Import all models so SQLAlchemy knows about them
from app.models import Product, Customer, Inquiry

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")