from sqlalchemy import Column, Integer, String, DECIMAL, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship
from models.base import Base

class Bill(Base):
    __tablename__ = 'bills'

    bill_id = Column(Integer, primary_key=True)
    member_id = Column(Integer, ForeignKey('members.person_id'), nullable=False)
    admin_id = Column(Integer, ForeignKey('admins.person_id'), nullable=False)
    date_issued = Column(TIMESTAMP)
    total_amount = Column(DECIMAL(10, 2))
    status = Column(String(20))

    # Relationships
    member = relationship("Member", back_populates="bills")
    admin = relationship("Admin", back_populates="processed_bills")
    line_items = relationship("BillLineItem", back_populates="bill")
    payments = relationship("Payment", back_populates="bill")

class BillLineItem(Base):
    __tablename__ = 'bill_line_items'

    line_item_id = Column(Integer, primary_key=True)
    bill_id = Column(Integer, ForeignKey('bills.bill_id'), nullable=False)
    description = Column(String(255))
    service_type = Column(String(50))
    amount = Column(DECIMAL(10, 2))

    # Relationships
    bill = relationship("Bill", back_populates="line_items")

class Payment(Base):
    __tablename__ = 'payments'

    payment_id = Column(Integer, primary_key=True)
    bill_id = Column(Integer, ForeignKey('bills.bill_id'), nullable=False)
    amount = Column(DECIMAL(10, 2))
    payment_date = Column(TIMESTAMP)
    method = Column(String(50))

    # Relationships
    bill = relationship("Bill", back_populates="payments")
