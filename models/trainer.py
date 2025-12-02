from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from models.person import Person

class Trainer(Person):
    __tablename__ = 'trainers'

    person_id = Column(Integer, ForeignKey('people.person_id'), primary_key=True)
    specialization = Column(String(100))

    # Relationships
    availabilities = relationship("TrainerAvailability", back_populates="trainer")
    events = relationship("Event", back_populates="trainer")

    __mapper_args__ = {
        'polymorphic_identity': 'trainer',
    }
