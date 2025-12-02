from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from models.event import Event

class ClassSchedule(Event):
    __tablename__ = 'class_schedules'

    event_id = Column(Integer, ForeignKey('events.event_id'), primary_key=True)
    class_type_id = Column(Integer, ForeignKey('class_types.class_type_id'), nullable=False)

    # Relationships
    class_type = relationship("ClassType", back_populates="schedules")
    registrations = relationship("ClassRegistration", back_populates="schedule")

    __mapper_args__ = {
        'polymorphic_identity': 'class_schedule',
    }
