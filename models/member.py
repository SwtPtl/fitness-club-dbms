from sqlalchemy import Column, String, Date, CHAR, TIMESTAMP, ForeignKey, Integer
from sqlalchemy.orm import relationship
from models.person import Person

class Member(Person):
    __tablename__ = 'members'

    person_id = Column(Integer, ForeignKey('people.person_id'), primary_key=True)
    password_hash = Column(String(255))
    phone = Column(String(15))
    dob = Column(Date)
    gender = Column(CHAR(1))
    join_date = Column(TIMESTAMP)

    # Relationships
    health_metrics = relationship("HealthMetric", back_populates="member")
    fitness_goals = relationship("FitnessGoal", back_populates="member")
    bills = relationship("Bill", back_populates="member")
    pt_sessions = relationship("PTSession", back_populates="member")
    class_registrations = relationship("ClassRegistration", back_populates="member")

    __mapper_args__ = {
        'polymorphic_identity': 'member',
    }
