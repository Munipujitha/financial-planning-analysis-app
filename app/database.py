from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config import DATABASE_URL
from app.models import Base, BusinessUnit
from app.config import VALID_BUSINESS_UNITS

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def create_tables():
    Base.metadata.create_all(bind=engine)


def get_db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def seed_business_units(db):
    existing_count = db.query(BusinessUnit).count()
    if existing_count > 0:
        return

    owners = {
        "Sales": ("North America", "Revenue Manager"),
        "Marketing": ("North America", "Marketing Finance Lead"),
        "Operations": ("Global", "Operations Controller"),
        "Finance": ("Global", "Finance Director"),
        "Technology": ("Global", "IT Finance Manager"),
    }

    for unit_name in VALID_BUSINESS_UNITS:
        region, owner = owners[unit_name]
        db.add(BusinessUnit(name=unit_name, region=region, owner=owner))
    db.commit()


def init_database():
    create_tables()
    db = SessionLocal()
    try:
        seed_business_units(db)
    finally:
        db.close()
