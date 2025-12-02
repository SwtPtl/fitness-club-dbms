from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from models import Base, Member, Trainer, Admin, Room, Equipment, ClassType, ClassSchedule, PTSession, HealthMetric, FitnessGoal, TrainerAvailability, Bill, BillLineItem
from db_config import DATABASE_URL
from datetime import datetime, timedelta, date
import random

# Connect to PostgreSQL
engine = create_engine(DATABASE_URL, echo=True)
Session = sessionmaker(bind=engine)
session = Session()

def seed():
    print("--- Seeding Database ---")
    
    # Clean slate (optional: comment out if you want to keep data)
    print("Dropping and recreating schema...")
    with engine.connect() as conn:
        conn.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public;"))
        conn.commit()
    
    Base.metadata.create_all(engine)

    # 1. Create Admins
    print("Creating Admins...")
    admin1 = Admin(first_name="Alice", last_name="Admin", email="alice@club.com", role="Manager")
    admin2 = Admin(first_name="Bob", last_name="Billing", email="bob@club.com", role="Finance")
    session.add_all([admin1, admin2])
    session.flush()

    # 2. Create Trainers
    print("Creating Trainers...")
    trainers = []
    specializations = ["Yoga", "HIIT", "Strength", "Cardio", "Pilates"]
    for i in range(4):
        t = Trainer(
            first_name=f"Trainer{i+1}", 
            last_name="Fit", 
            email=f"trainer{i+1}@club.com", 
            specialization=random.choice(specializations)
        )
        session.add(t)
        trainers.append(t)
    session.flush()

    # Set Availability for Trainers
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    for t in trainers:
        for day in days:
            avail = TrainerAvailability(
                trainer_id=t.person_id,
                day_of_week=day,
                start_time=datetime.strptime("08:00", "%H:%M").time(),
                end_time=datetime.strptime("16:00", "%H:%M").time()
            )
            session.add(avail)

    # 3. Create Members
    print("Creating Members...")
    members = []
    for i in range(10):
        m = Member(
            first_name=f"Member{i+1}", 
            last_name="Active", 
            email=f"member{i+1}@gmail.com", 
            password_hash="password",
            phone=f"555-010{i}",
            dob=date(1990 + i, 1, 1),
            gender=random.choice(["M", "F"]),
            join_date=datetime.now() - timedelta(days=random.randint(0, 365))
        )
        session.add(m)
        members.append(m)
    session.flush()

    # Add Goals and Metrics
    for m in members:
        # Goal
        goal = FitnessGoal(
            member_id=m.person_id,
            description=random.choice(["Lose 5kg", "Run 5k", "Build Muscle", "Improve Flexibility"]),
            deadline=date.today() + timedelta(days=90),
            status="Active"
        )
        session.add(goal)
        
        # Metrics (History)
        base_weight = random.randint(60, 100)
        for j in range(3):
            metric = HealthMetric(
                member_id=m.person_id,
                date_recorded=datetime.now() - timedelta(days=30*j),
                type="Weight",
                value=base_weight + random.uniform(-2, 2)
            )
            session.add(metric)

    # 4. Create Rooms & Equipment
    print("Creating Resources...")
    rooms = [
        Room(name="Main Gym", type="Gym", max_capacity=100),
        Room(name="Yoga Studio", type="Studio", max_capacity=20),
        Room(name="Spin Room", type="Studio", max_capacity=30)
    ]
    session.add_all(rooms)
    session.flush()

    equipment = [
        Equipment(name="Treadmill 1", type="Cardio", status="Good", room_id=rooms[0].room_id),
        Equipment(name="Dumbbell Set", type="Strength", status="Good", room_id=rooms[0].room_id),
        Equipment(name="Yoga Mats", type="Accessory", status="Fair", room_id=rooms[1].room_id)
    ]
    session.add_all(equipment)

    # 5. Create Class Types & Schedule
    print("Scheduling Classes...")
    
    # Disable trigger to allow bulk seeding without overlap checks (or handle overlaps)
    # Note: In a real app we'd want to check, but for random seeding it's easier to disable
    with engine.connect() as conn:
        conn.execute(text("ALTER TABLE events DISABLE TRIGGER trg_check_trainer_overlap;"))
        conn.commit()

    class_types = [
        ClassType(name="Morning Yoga", default_duration=60),
        ClassType(name="HIIT Blast", default_duration=45),
        ClassType(name="Spin Class", default_duration=50)
    ]
    session.add_all(class_types)
    session.flush()

    # Schedule for next week
    start_date = datetime.now().replace(hour=9, minute=0, second=0, microsecond=0)
    for i in range(5): # 5 days
        for ct in class_types:
            sched = ClassSchedule(
                class_type_id=ct.class_type_id,
                trainer_id=random.choice(trainers).person_id,
                room_id=random.choice(rooms).room_id,
                start_time=start_date + timedelta(days=i, hours=random.randint(0, 5)),
                end_time=start_date + timedelta(days=i, hours=random.randint(0, 5), minutes=ct.default_duration)
            )
            session.add(sched)

    # 6. Create PT Sessions
    print("Booking PT Sessions...")
    for i in range(5):
        pt = PTSession(
            member_id=random.choice(members).person_id,
            trainer_id=random.choice(trainers).person_id,
            room_id=rooms[0].room_id,
            start_time=datetime.now() + timedelta(days=i+1, hours=10),
            end_time=datetime.now() + timedelta(days=i+1, hours=11),
            status="Scheduled",
            notes="Focus on form"
        )
        session.add(pt)

    # 7. Create Bills
    print("Generating Bills...")
    for m in members[:3]: # Bill first 3 members
        bill = Bill(
            member_id=m.person_id,
            admin_id=admin2.person_id,
            date_issued=datetime.now(),
            total_amount=100.00,
            status="Unpaid"
        )
        session.add(bill)
        session.flush()
        
        li = BillLineItem(
            bill_id=bill.bill_id,
            description="Monthly Membership",
            service_type="Subscription",
            amount=100.00
        )
        session.add(li)

    session.commit()
    
    # Re-enable trigger
    with engine.connect() as conn:
        conn.execute(text("ALTER TABLE events ENABLE TRIGGER trg_check_trainer_overlap;"))
        conn.commit()

    print("--- Seeding Complete! ---")

if __name__ == "__main__":
    try:
        seed()
    except Exception as e:
        print(f"Error seeding data: {e}")
        session.rollback()
    finally:
        session.close()
