# Final Project Report
**Health and Fitness Club Management System**

**Course:** COMP 3005 - Database Management Systems  
**Term:** Fall 2025  
**Instructor:** Abdelghny Orogat  
**Student:** Swet Patel  
**Student ID:** 101311677  

---

## 1. Introduction
The objective of this project was to design and implement a comprehensive Health and Fitness Club Management System. The system facilitates the daily operations of a fitness center, managing interactions between Members, Trainers, and Administrators. It is built using **Python** and **SQLAlchemy (ORM)** with a **PostgreSQL** backend, demonstrating advanced database concepts such as inheritance mapping, normalization, and data integrity enforcement via triggers.

## 2. Conceptual Design (ER Model)
The Entity-Relationship (ER) model was designed to capture the complex relationships within the fitness club.

### Key Entities
- **Person**: A base entity representing any individual in the system.
    - **Member**: Inherits from Person. Attributes: `join_date`, `fitness_goals`, `health_metrics`.
    - **Trainer**: Inherits from Person. Attributes: `specialization`, `availability`.
    - **Admin**: Inherits from Person. Attributes: `role`.
- **Event**: A base entity representing scheduled activities.
    - **PTSession**: A 1-on-1 session between a Member and a Trainer.
    - **ClassSchedule**: A group class instance (e.g., "Yoga at 9 AM").
- **Resource**: Includes `Room` and `Equipment` managed by Admins.
- **Finance**: Includes `Bill` and `Payment` to track financial transactions.

### Key Relationships
- **Inheritance (IS-A)**: Modeled for `Person` and `Event` hierarchies.
- **Many-to-Many**: `Members` register for `ClassSchedules` via a `ClassRegistration` associative entity.
- **One-to-Many**: A `Trainer` conducts many `Events`; a `Member` has many `HealthMetrics`.

*(look at `docs/ERD.pdf` for the complete diagram)*

## 3. Logical Design & Normalization
The database schema was designed to adhere to the **Third Normal Form (3NF)** to minimize redundancy and ensure data integrity.

- **1NF**: All attributes are atomic (e.g., `first_name`, `last_name`).
- **2NF**: All non-key attributes depend on the full primary key. Associative entities like `ClassRegistration` use composite or surrogate keys to maintain this.
- **3NF**: Transitive dependencies were removed. For example, `ClassType` details (name, duration) were separated from `ClassSchedule` to prevent redundancy.

## 4. Physical Design & ORM Implementation
This project utilizes **SQLAlchemy**, a Python ORM library, to define and interact with the database.

### ORM Strategy
We employed **Joined Table Inheritance** for the `Person` and `Event` hierarchies. This maps the parent class to a base table and child classes to separate tables containing only their specific attributes, linked by foreign keys.

**Code Example (Person Hierarchy):**
```python
class Person(Base):
    __tablename__ = 'people'
    person_id = Column(Integer, primary_key=True)
    type = Column(String(50))
    __mapper_args__ = {'polymorphic_on': type}

class Member(Person):
    __tablename__ = 'members'
    person_id = Column(Integer, ForeignKey('people.person_id'), primary_key=True)
    __mapper_args__ = {'polymorphic_identity': 'member'}
```

### Advanced SQL Features
Despite using an ORM, we implemented mandatory SQL features using SQLAlchemy's `DDL` constructs:
1.  **SQL View (`v_member_dashboard`)**: Aggregates member details, latest weight, and active goals into a single queryable view.
2.  **SQL Trigger (`trg_check_trainer_overlap`)**: A PL/pgSQL function that runs `BEFORE INSERT` on the `events` table to ensure a trainer is not double-booked.
3.  **Index**: Created on `events(trainer_id, start_time)` to optimize schedule lookups.

## 5. Application Functionality
The application is structured into a **Service Layer** and a **CLI Frontend**.

### Implemented Functions
- **Member Operations**:
    - **Registration**: Creates a new Member entity.
    - **Dashboard**: Retrieves data from the SQL View.
    - **Booking**: Schedules PT sessions (validating against the Trigger).
- **Trainer Operations**:
    - **Schedule View**: Lists assigned events.
    - **Member Search**: Allows trainers to view client profiles.
- **Admin Operations**:
    - **Class Scheduling**: Creates new class instances.
    - **Billing**: Generates invoices and processes payments.

## 6. Conclusion
The implemented system should meets all functional and non-functional requirements.
