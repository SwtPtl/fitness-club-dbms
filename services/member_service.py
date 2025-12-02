from sqlalchemy import text
from sqlalchemy.orm import Session
from models import Member, HealthMetric, FitnessGoal, PTSession, ClassRegistration, ClassSchedule, Event
from datetime import datetime

class MemberService:
    @staticmethod
    def register_member(session: Session, first_name, last_name, email, password, phone, dob, gender):
        new_member = Member(
            first_name=first_name,
            last_name=last_name,
            email=email,
            password_hash=password, 
            phone=phone,
            dob=dob,
            gender=gender,
            join_date=datetime.now()
        )
        session.add(new_member)
        session.commit()
        return new_member

    @staticmethod
    def get_member_profile(session: Session, member_id):
        return session.query(Member).get(member_id)

    @staticmethod
    def update_profile(session: Session, member_id, **kwargs):
        member = session.query(Member).get(member_id)
        if member:
            for key, value in kwargs.items():
                setattr(member, key, value)
            session.commit()
        return member

    @staticmethod
    def add_health_metric(session: Session, member_id, type, value, note=None):
        metric = HealthMetric(
            member_id=member_id,
            date_recorded=datetime.now(),
            type=type,
            value=value,
            note=note
        )
        session.add(metric)
        session.commit()
        return metric

    @staticmethod
    def get_dashboard(session: Session, member_id):
        # Query the SQL View
        result = session.execute(
            text("SELECT * FROM v_member_dashboard WHERE person_id = :pid"),
            {"pid": member_id}
        ).fetchone()
        
        # Get upcoming events
        # PTSession inherits from Event, so we can query it directly and filter by start_time
        upcoming_sessions = session.query(PTSession).filter(
            PTSession.member_id == member_id,
            PTSession.start_time > datetime.now()
        ).all()
        
        return result, upcoming_sessions

    @staticmethod
    def book_pt_session(session: Session, member_id, trainer_id, room_id, start_time, end_time, notes=None):
        # Trigger will handle overlap check for trainer
        new_session = PTSession(
            member_id=member_id,
            trainer_id=trainer_id,
            room_id=room_id,
            start_time=start_time,
            end_time=end_time,
            status="Scheduled",
            notes=notes
        )
        session.add(new_session)
        session.commit()
        return new_session

    @staticmethod
    def register_class(session: Session, member_id, schedule_id):
        # Check capacity
        registration = ClassRegistration(
            member_id=member_id,
            schedule_id=schedule_id,
            registration_date=datetime.now(),
            status="Registered"
        )
        session.add(registration)
        session.commit()
        return registration
