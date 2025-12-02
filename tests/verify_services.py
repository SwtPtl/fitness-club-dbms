import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from models import Base, Member, Trainer, Admin, Room, ClassType, Equipment
from db_config import DATABASE_URL
from services.member_service import MemberService
from services.trainer_service import TrainerService
from services.admin_service import AdminService
from datetime import datetime, timedelta

# Connect to PostgreSQL
engine = create_engine(DATABASE_URL, echo=False)
Session = sessionmaker(bind=engine)
session = Session()

try:
    print("--- Verifying Service Layer ---")

    # 1. Member Service
    print("\n1. Testing Member Service...")
    # Register
    email = f"test_member_{datetime.now().timestamp()}@example.com"
    member = MemberService.register_member(
        session, "Test", "Member", email, "pass123", "555-0101", datetime(1990, 1, 1).date(), "M"
    )
    print(f"Registered Member: {member.first_name} (ID: {member.person_id})")
    
    # Add Metric
    MemberService.add_health_metric(session, member.person_id, "Weight", 80.0)
    
    # Dashboard
    profile, events = MemberService.get_dashboard(session, member.person_id)
    assert profile.last_weight == 80.0
    print("Dashboard verified.")

    # 2. Trainer Service
    print("\n2. Testing Trainer Service...")
    # Create Trainer (manually for now as no register service for trainer)
    trainer = Trainer(first_name="Test", last_name="Trainer", email=f"trainer_{datetime.now().timestamp()}@example.com", specialization="HIIT")
    session.add(trainer)
    session.commit()
    
    # Set Availability
    TrainerService.set_availability(session, trainer.person_id, "Monday", datetime.strptime("09:00", "%H:%M").time(), datetime.strptime("17:00", "%H:%M").time())
    print("Availability set.")

    # Search Member
    results = TrainerService.search_member(session, "Test Member")
    assert len(results) > 0
    print("Member search verified.")

    # 3. Admin Service
    print("\n3. Testing Admin Service...")
    # Create Admin
    admin = Admin(first_name="Test", last_name="Admin", email=f"admin_{datetime.now().timestamp()}@example.com", role="Manager")
    session.add(admin)
    session.commit()

    # Create Room & Class Type
    room = Room(name="Main Hall", type="Hall", max_capacity=50)
    session.add(room)
    ctype = ClassType(name="Zumba", default_duration=60)
    session.add(ctype)
    session.commit()

    # Schedule Class
    start = datetime.now() + timedelta(days=1)
    end = start + timedelta(hours=1)
    AdminService.create_class_schedule(session, ctype.class_type_id, trainer.person_id, room.room_id, start, end)
    print("Class scheduled.")

    # Generate Bill
    bill = AdminService.generate_bill(session, admin.person_id, member.person_id, [{'desc': 'Membership', 'type': 'Sub', 'amount': 50.0}])
    assert bill.total_amount == 50.0
    print(f"Bill generated: ${bill.total_amount}")

    print("\nAll Services Verified Successfully!")

except Exception as e:
    print(f"\nVerification Failed: {e}")
    import traceback
    traceback.print_exc()
    raise
finally:
    session.close()
