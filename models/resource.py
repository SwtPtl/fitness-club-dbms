from sqlalchemy import Column, Integer, String, Boolean, Time, Date, Text, ForeignKey
from sqlalchemy.orm import relationship
from models.base import Base

class Room(Base):
    __tablename__ = 'rooms'

    room_id = Column(Integer, primary_key=True)
    name = Column(String(50))
    type = Column(String(50))
    max_capacity = Column(Integer)

    # Relationships
    events = relationship("Event", back_populates="room")
    equipment = relationship("Equipment", back_populates="room")

class Equipment(Base):
    __tablename__ = 'equipment'

    equip_id = Column(Integer, primary_key=True)
    room_id = Column(Integer, ForeignKey('rooms.room_id'), nullable=False)
    name = Column(String(100))
    type = Column(String(50))
    purchase_date = Column(Date)
    status = Column(String(20))

    # Relationships
    room = relationship("Room", back_populates="equipment")
    maintenance_logs = relationship("MaintenanceLog", back_populates="equipment")

class MaintenanceLog(Base):
    __tablename__ = 'maintenance_logs'

    log_id = Column(Integer, primary_key=True)
    equip_id = Column(Integer, ForeignKey('equipment.equip_id'), nullable=False)
    admin_id = Column(Integer, ForeignKey('admins.person_id'), nullable=False)
    description = Column(Text)
    report_date = Column(Date)
    resolution_date = Column(Date)
    status = Column(String(20))

    # Relationships
    equipment = relationship("Equipment", back_populates="maintenance_logs")
    admin = relationship("Admin", back_populates="maintenance_logs")

class TrainerAvailability(Base):
    __tablename__ = 'trainer_availabilities'

    avail_id = Column(Integer, primary_key=True)
    trainer_id = Column(Integer, ForeignKey('trainers.person_id'), nullable=False)
    day_of_week = Column(String(10))
    start_time = Column(Time)
    end_time = Column(Time)
    is_recurring = Column(Boolean)

    # Relationships
    trainer = relationship("Trainer", back_populates="availabilities")
