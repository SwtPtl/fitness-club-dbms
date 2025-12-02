from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from models.person import Person

class Admin(Person):
    __tablename__ = 'admins'

    person_id = Column(Integer, ForeignKey('people.person_id'), primary_key=True)
    role = Column(String(50))

    # Relationships
    maintenance_logs = relationship("MaintenanceLog", back_populates="admin")
    processed_bills = relationship("Bill", back_populates="admin")

    __mapper_args__ = {
        'polymorphic_identity': 'admin',
    }
