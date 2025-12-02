from sqlalchemy.orm import Session
from models import Admin, ClassSchedule, Room, MaintenanceLog, Bill, BillLineItem, Payment
from datetime import datetime

class AdminService:
    @staticmethod
    def create_class_schedule(session: Session, class_type_id, trainer_id, room_id, start_time, end_time):
        # Check room availability 
        # Trigger handles trainer overlap
        new_class = ClassSchedule(
            class_type_id=class_type_id,
            trainer_id=trainer_id,
            room_id=room_id,
            start_time=start_time,
            end_time=end_time
        )
        session.add(new_class)
        session.commit()
        return new_class

    @staticmethod
    def log_maintenance(session: Session, admin_id, equip_id, description):
        log = MaintenanceLog(
            admin_id=admin_id,
            equip_id=equip_id,
            description=description,
            report_date=datetime.now().date(),
            status="Reported"
        )
        session.add(log)
        session.commit()
        return log

    @staticmethod
    def generate_bill(session: Session, admin_id, member_id, items):
        # items is list of dicts: {'desc': str, 'type': str, 'amount': float}
        total = sum(item['amount'] for item in items)
        
        bill = Bill(
            member_id=member_id,
            admin_id=admin_id,
            date_issued=datetime.now(),
            total_amount=total,
            status="Unpaid"
        )
        session.add(bill)
        session.flush() # Get bill_id

        for item in items:
            line_item = BillLineItem(
                bill_id=bill.bill_id,
                description=item['desc'],
                service_type=item['type'],
                amount=item['amount']
            )
            session.add(line_item)
        
        session.commit()
        return bill

    @staticmethod
    def process_payment(session: Session, bill_id, amount, method):
        payment = Payment(
            bill_id=bill_id,
            amount=amount,
            payment_date=datetime.now(),
            method=method
        )
        session.add(payment)
        
        # Update bill status
        bill = session.query(Bill).get(bill_id)
        # Check if fully paid
        bill.status = "Paid" 
        
        session.commit()
        return payment
