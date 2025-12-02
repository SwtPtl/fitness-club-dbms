
import sys
from datetime import datetime, timedelta
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db_config import DATABASE_URL
from models import Base
from services.member_service import MemberService
from services.trainer_service import TrainerService
from services.admin_service import AdminService

# Setup DB
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

def print_header(title):
    print("\n" + "="*40)
    print(f" {title}")
    print("="*40)

def member_menu():
    print_header("MEMBER PORTAL")
    email = input("Enter your email to login (or 'new' to register): ")
    
    member = None
    if email.lower() == 'new':
        print("\n--- Registration ---")
        fname = input("First Name: ")
        lname = input("Last Name: ")
        email = input("Email: ")
        password = input("Password: ")
        phone = input("Phone: ")
        dob = datetime.strptime(input("DOB (YYYY-MM-DD): "), "%Y-%m-%d").date()
        gender = input("Gender (M/F/O): ")
        try:
            member = MemberService.register_member(session, fname, lname, email, password, phone, dob, gender)
            print(f"Welcome, {member.first_name}! ID: {member.person_id}")
        except Exception as e:
            print(f"Error registering: {e}")
            return
    else:
        # Simplified login: find by email
        from models import Member
        member = session.query(Member).filter_by(email=email).first()
        if not member:
            print("Member not found.")
            return
        print(f"Welcome back, {member.first_name}!")

    while True:
        print("\n1. View Dashboard")
        print("2. Update Profile")
        print("3. Add Health Metric")
        print("4. Book PT Session")
        print("5. Logout")
        choice = input("Select option: ")

        if choice == '1':
            profile, events = MemberService.get_dashboard(session, member.person_id)
            print("\n--- Dashboard ---")
            print(f"Name: {profile.first_name} {profile.last_name}")
            print(f"Latest Weight: {profile.last_weight} kg")
            print(f"Current Goal: {profile.current_goal}")
            print("\nUpcoming Sessions:")
            for e in events:
                print(f" - {e.start_time}: Session with Trainer ID {e.trainer_id}")
        
        elif choice == '2':
            phone = input("New Phone (leave blank to skip): ")
            updates = {}
            if phone: updates['phone'] = phone
            MemberService.update_profile(session, member.person_id, **updates)
            print("Profile updated.")

        elif choice == '3':
            m_type = input("Metric Type (Weight/Heart Rate): ")
            val = float(input("Value: "))
            MemberService.add_health_metric(session, member.person_id, m_type, val)
            print("Metric recorded.")

        elif choice == '4':
            t_id = int(input("Trainer ID: "))
            r_id = int(input("Room ID: "))
            start_str = input("Start Time (YYYY-MM-DD HH:MM): ")
            start = datetime.strptime(start_str, "%Y-%m-%d %H:%M")
            end = start + timedelta(hours=1)
            try:
                MemberService.book_pt_session(session, member.person_id, t_id, r_id, start, end)
                print("Session booked successfully!")
            except Exception as e:
                print(f"Booking failed: {e}")

        elif choice == '5':
            break

def trainer_menu():
    print_header("TRAINER PORTAL")
    t_id = int(input("Enter Trainer ID: "))
    
    while True:
        print("\n1. View Schedule")
        print("2. Set Availability")
        print("3. Search Member")
        print("4. Logout")
        choice = input("Select option: ")

        if choice == '1':
            events = TrainerService.get_schedule(session, t_id)
            print("\n--- My Schedule ---")
            for e in events:
                print(f" - {e.start_time} to {e.end_time} | Room: {e.room_id} | Type: {e.type}")

        elif choice == '2':
            day = input("Day (Monday, Tuesday...): ")
            start = input("Start Time (HH:MM:SS): ")
            end = input("End Time (HH:MM:SS): ")
            TrainerService.set_availability(session, t_id, day, start, end)
            print("Availability set.")

        elif choice == '3':
            name = input("Member Name: ")
            results = TrainerService.search_member(session, name)
            print("\n--- Search Results ---")
            for r in results:
                print(f"Name: {r['name']} | Email: {r['email']}")
                print(f"Goal: {r['goal']} | Last Metric: {r['last_metric']}")
                print("-" * 20)

        elif choice == '4':
            break

def admin_menu():
    print_header("ADMIN PORTAL")
    a_id = int(input("Enter Admin ID: "))

    while True:
        print("\n1. Create Class Schedule")
        print("2. Log Maintenance")
        print("3. Generate Bill")
        print("4. Logout")
        choice = input("Select option: ")

        if choice == '1':
            c_id = int(input("Class Type ID: "))
            t_id = int(input("Trainer ID: "))
            r_id = int(input("Room ID: "))
            start_str = input("Start Time (YYYY-MM-DD HH:MM): ")
            start = datetime.strptime(start_str, "%Y-%m-%d %H:%M")
            end = start + timedelta(hours=1)
            try:
                AdminService.create_class_schedule(session, c_id, t_id, r_id, start, end)
                print("Class scheduled.")
            except Exception as e:
                print(f"Error: {e}")

        elif choice == '2':
            e_id = int(input("Equipment ID: "))
            desc = input("Description: ")
            AdminService.log_maintenance(session, a_id, e_id, desc)
            print("Maintenance logged.")

        elif choice == '3':
            m_id = int(input("Member ID: "))
            desc = input("Item Description: ")
            s_type = input("Service Type: ")
            amt = float(input("Amount: "))
            bill = AdminService.generate_bill(session, a_id, m_id, [{'desc': desc, 'type': s_type, 'amount': amt}])
            print(f"Bill generated. ID: {bill.bill_id}, Total: ${bill.total_amount}")

        elif choice == '4':
            break

def main():
    while True:
        print_header("FITNESS CLUB MANAGEMENT SYSTEM")
        print("1. Member Login")
        print("2. Trainer Login")
        print("3. Admin Login")
        print("4. Exit")
        
        choice = input("Select Role: ")
        
        if choice == '1':
            member_menu()
        elif choice == '2':
            trainer_menu()
        elif choice == '3':
            admin_menu()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
