from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import PTSession, Trainer, Room, Member
from db_config import DATABASE_URL
from datetime import datetime, timedelta
import sys

# Setup
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

print("--- EDGE CASE 1: TRIGGER DEMO ---")

# 1. Get a Trainer and Room
trainer = session.query(Trainer).first()
room = session.query(Room).first()
member = session.query(Member).first()

if not trainer or not room:
    print("Error: Need seed data. Run 'python seed_data.py' first.")
    sys.exit(1)

start_time = datetime.now() + timedelta(days=10, hours=10) # Future date
end_time = start_time + timedelta(hours=1)

print(f"Trainer: {trainer.first_name} (ID: {trainer.person_id})")
print(f"Time: {start_time}")

# 2. Book First Session
print("\n1. Booking first session...")
try:
    s1 = PTSession(
        member_id=member.person_id,
        trainer_id=trainer.person_id,
        room_id=room.room_id,
        start_time=start_time,
        end_time=end_time,
        status="Scheduled"
    )
    session.add(s1)
    session.commit()
    print("✓ First PT session booked successfully.")
except Exception as e:
    print(f"Setup failed: {e}")
    session.rollback()

# 3. Attempt Overlap
print("\n2. Attempting to book OVERLAPPING session...")
try:
    s2 = PTSession(
        member_id=member.person_id,
        trainer_id=trainer.person_id, # SAME TRAINER
        room_id=room.room_id,
        start_time=start_time,        # SAME TIME
        end_time=end_time,
        status="Scheduled"
    )
    session.add(s2)
    session.commit()
    print("❌ FAIL: The database allowed the overlap! Trigger not working.")
except Exception as e:
    print("✓ TRIGGER BLOCKED: Trainer has overlapping session")
    print(f"  (Database Error: {e.orig})")
    session.rollback()

print("\n--- DEMO COMPLETE ---")
