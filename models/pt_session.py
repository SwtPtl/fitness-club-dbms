from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from models.event import Event

class PTSession(Event):
    __tablename__ = 'pt_sessions'

    event_id = Column(Integer, ForeignKey('events.event_id'), primary_key=True)
    member_id = Column(Integer, ForeignKey('members.person_id'), nullable=False)
    status = Column(String(20))
    notes = Column(Text)

    # Relationships
    member = relationship("Member", back_populates="pt_sessions")

    __mapper_args__ = {
        'polymorphic_identity': 'pt_session',
    }
