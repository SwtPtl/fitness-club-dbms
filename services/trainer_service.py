from sqlalchemy.orm import Session
from models import Trainer, TrainerAvailability, Event, Member, HealthMetric, FitnessGoal

class TrainerService:
    @staticmethod
    def set_availability(session: Session, trainer_id, day, start, end, is_recurring=True):
        avail = TrainerAvailability(
            trainer_id=trainer_id,
            day_of_week=day,
            start_time=start,
            end_time=end,
            is_recurring=is_recurring
        )
        session.add(avail)
        session.commit()
        return avail

    @staticmethod
    def get_schedule(session: Session, trainer_id):
        return session.query(Event).filter(Event.trainer_id == trainer_id).order_by(Event.start_time).all()

    @staticmethod
    def search_member(session: Session, name_query):
        # Read-only view of member data
        # Split query to handle "First Last"
        parts = name_query.split()
        if len(parts) > 1:
             members = session.query(Member).filter(
                (Member.first_name.ilike(f"%{parts[0]}%")) & 
                (Member.last_name.ilike(f"%{parts[1]}%"))
            ).all()
        else:
            members = session.query(Member).filter(
                (Member.first_name.ilike(f"%{name_query}%")) | 
                (Member.last_name.ilike(f"%{name_query}%"))
            ).all()
        
        results = []
        for m in members:
            # Get latest goal and metric
            latest_goal = session.query(FitnessGoal).filter_by(member_id=m.person_id, status='Active').first()
            latest_metric = session.query(HealthMetric).filter_by(member_id=m.person_id).order_by(HealthMetric.date_recorded.desc()).first()
            
            results.append({
                "name": f"{m.first_name} {m.last_name}",
                "email": m.email,
                "goal": latest_goal.description if latest_goal else "None",
                "last_metric": f"{latest_metric.type}: {latest_metric.value}" if latest_metric else "None"
            })
        return results
