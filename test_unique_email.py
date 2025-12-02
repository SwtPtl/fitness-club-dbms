from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Member
from db_config import DATABASE_URL
from datetime import date
import sys

# Setup
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

print("--- EDGE CASE 2: UNIQUE EMAIL DEMO ---")

email = "duplicate@test.com"

# 1. Register First User
print(f"\n1. Registering first user with email: {email}")
try:
    # Check if exists and delete to ensure clean test
    existing = session.query(Member).filter_by(email=email).first()
    if existing:
        session.delete(existing)
        session.commit()

    m1 = Member(
        first_name="User1", last_name="Test", email=email,
        password_hash="pw", phone="123", dob=date(1990,1,1), gender="M"
    )
    session.add(m1)
    session.commit()
    print("✓ User 1 registered successfully.")
except Exception as e:
    print(f"Setup failed: {e}")
    session.rollback()

# 2. Register Second User (Same Email)
print(f"\n2. Attempting to register User 2 with SAME email: {email}")
try:
    m2 = Member(
        first_name="User2", last_name="Test", email=email, # DUPLICATE
        password_hash="pw", phone="123", dob=date(1990,1,1), gender="M"
    )
    session.add(m2)
    session.commit()
    print("❌ FAIL: Database allowed duplicate email!")
except Exception as e:
    print("✓ CONSTRAINT VIOLATION: Database blocked duplicate email.")
    print(f"  (Error: {e.orig})")
    session.rollback()

print("\n--- DEMO COMPLETE ---")
