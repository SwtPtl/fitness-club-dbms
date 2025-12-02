from sqlalchemy import Column, Integer, String, Float, Text, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship
from models.base import Base

class HealthMetric(Base):
    __tablename__ = 'health_metrics'

    metric_id = Column(Integer, primary_key=True)
    member_id = Column(Integer, ForeignKey('members.person_id'), nullable=False)
    date_recorded = Column(TIMESTAMP)
    type = Column(String(50))
    value = Column(Float)
    note = Column(Text)

    # Relationships
    member = relationship("Member", back_populates="health_metrics")

class FitnessGoal(Base):
    __tablename__ = 'fitness_goals'

    goal_id = Column(Integer, primary_key=True)
    member_id = Column(Integer, ForeignKey('members.person_id'), nullable=False)
    description = Column(String(255))
    target_value = Column(Float)
    deadline = Column(TIMESTAMP) # Using TIMESTAMP for DATE as per ERD/SQLAlchemy mapping
    status = Column(String(20))

    # Relationships
    member = relationship("Member", back_populates="fitness_goals")

class ClassType(Base):
    __tablename__ = 'class_types'

    class_type_id = Column(Integer, primary_key=True)
    name = Column(String(100))
    description = Column(Text)
    default_duration = Column(Integer)

    # Relationships
    schedules = relationship("ClassSchedule", back_populates="class_type")

class ClassRegistration(Base):
    __tablename__ = 'class_registrations'

    registration_id = Column(Integer, primary_key=True)
    member_id = Column(Integer, ForeignKey('members.person_id'), nullable=False)
    schedule_id = Column(Integer, ForeignKey('class_schedules.event_id'), nullable=False)
    registration_date = Column(TIMESTAMP)
    status = Column(String(20))

    # Relationships
    member = relationship("Member", back_populates="class_registrations")
    schedule = relationship("ClassSchedule", back_populates="registrations")
