from sqlalchemy import Column, Integer, TIMESTAMP, ForeignKey, String
from sqlalchemy.orm import relationship
from models.base import Base

class Event(Base):
    __tablename__ = 'events'

    event_id = Column(Integer, primary_key=True)
    trainer_id = Column(Integer, ForeignKey('trainers.person_id'), nullable=False)
    room_id = Column(Integer, ForeignKey('rooms.room_id'), nullable=False)
    start_time = Column(TIMESTAMP)
    end_time = Column(TIMESTAMP)
    type = Column(String(50))

    # Relationships
    trainer = relationship("Trainer", back_populates="events")
    room = relationship("Room", back_populates="events")

    __mapper_args__ = {
        'polymorphic_identity': 'event',
        'polymorphic_on': type
    }
