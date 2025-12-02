from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Member, HealthMetric
from db_config import DATABASE_URL
from datetime import datetime, timedelta
import time

# Setup
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

print("--- EDGE CASE 3: HEALTH METRIC HISTORY DEMO ---")

# Get a member
member = session.query(Member).first()
print(f"Member: {member.first_name} {member.last_name}")

# 1. Add 3 Metrics
print("\n1. Adding 3 weight measurements...")
weights = [70.0, 69.5, 68.0]

for w in weights:
    metric = HealthMetric(
        member_id=member.person_id,
        date_recorded=datetime.now(),
        type="Weight",
        value=w
    )
    session.add(metric)
    session.commit()
    print(f"   -> Recorded: {w} kg")
    time.sleep(1) # Small delay to ensure timestamp diff

# 2. Query History
print("\n2. Querying full history from database...")
history = session.query(HealthMetric).filter_by(
    member_id=member.person_id, 
    type="Weight"
).order_by(HealthMetric.date_recorded.desc()).limit(5).all()

print(f"\nFound {len(history)} records (showing last 5):")
for h in history:
    print(f" - [{h.date_recorded.strftime('%H:%M:%S')}] Weight: {h.value} kg")

if len(history) >= 3:
    print("\n✓ SUCCESS: History preserved. Records are not overwritten.")
else:
    print("\n❌ FAIL: History not found.")

print("\n--- DEMO COMPLETE ---")
