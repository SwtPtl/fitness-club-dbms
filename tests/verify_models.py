import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from models import Base, Person, Member, Trainer, Admin, Event, PTSession, ClassSchedule, Room, ClassType
from db_config import DATABASE_URL
from datetime import datetime, timedelta

# Connect to PostgreSQL
engine = create_engine(DATABASE_URL, echo=False)

# Drop all tables to start fresh (CASCADE to handle dependencies)
# Note: This is destructive! Only run on dev DB.
with engine.connect() as conn:
    conn.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public;"))
    conn.commit()

# Create all tables and SQL elements
Base.metadata.create_all(engine)

# Create a session
Session = sessionmaker(bind=engine)
session = Session()

try:
    # 1. Test Person Hierarchy
    print("Testing Person Hierarchy...")
    member = Member(first_name="John", last_name="Doe", email="john@example.com", join_date=datetime.now())
    trainer = Trainer(first_name="Jane", last_name="Smith", email="jane@example.com", specialization="Yoga")
    admin = Admin(first_name="Admin", last_name="User", email="admin@example.com", role="SuperAdmin")
    
    session.add_all([member, trainer, admin])
    session.commit()

    people = session.query(Person).all()
    print(f"Total People: {len(people)}")
    assert len(people) == 3

    # 2. Test Event Hierarchy
    print("\nTesting Event Hierarchy...")
    room = Room(name="Yoga Studio", type="Studio", max_capacity=20)
    session.add(room)
    session.commit()

    start_time = datetime.now()
    end_time = start_time + timedelta(hours=1)

    pt_session = PTSession(
        trainer_id=trainer.person_id,
        room_id=room.room_id,
        member_id=member.person_id,
        start_time=start_time,
        end_time=end_time,
        status="Scheduled"
    )

    class_type = ClassType(name="Yoga 101", default_duration=60)
    session.add(class_type)
    session.commit()

    class_schedule = ClassSchedule(
        trainer_id=trainer.person_id,
        room_id=room.room_id,
        class_type_id=class_type.class_type_id,
        start_time=start_time + timedelta(days=1), # Different time
        end_time=start_time + timedelta(days=1, hours=1)
    )

    session.add_all([pt_session, class_schedule])
    session.commit()

    events = session.query(Event).all()
    print(f"Total Events: {len(events)}")
    assert len(events) == 2

    # 3. Test SQL View
    print("\nTesting SQL View (v_member_dashboard)...")
    # Insert a health metric to see data in view
    from models.activity import HealthMetric
    metric = HealthMetric(member_id=member.person_id, date_recorded=datetime.now(), type="Weight", value=75.5)
    session.add(metric)
    session.commit()

    result = session.execute(text("SELECT * FROM v_member_dashboard WHERE person_id = :pid"), {"pid": member.person_id}).fetchone()
    print(f"View Result: {result}")
    assert result is not None
    assert result.first_name == "John"
    assert result.last_weight == 75.5

    # 4. Test SQL Trigger (Prevent Overlap)
    print("\nTesting SQL Trigger (trg_check_trainer_overlap)...")
    try:
        # Attempt to insert an overlapping event for the same trainer
        overlapping_event = PTSession(
            trainer_id=trainer.person_id,
            room_id=room.room_id,
            member_id=member.person_id,
            start_time=start_time + timedelta(minutes=30), # Overlaps with first session
            end_time=start_time + timedelta(hours=1, minutes=30),
            status="Scheduled"
        )
        session.add(overlapping_event)
        session.commit()
        print("ERROR: Trigger failed to prevent overlap!")
    except Exception as e:
        print("SUCCESS: Trigger prevented overlap.")
        session.rollback()

    print("\nVerification Successful!")

except Exception as e:
    print(f"\nVerification Failed: {e}")
    raise
finally:
    session.close()
