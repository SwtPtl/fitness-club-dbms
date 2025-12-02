# ER to Relational Mapping

This document explains how conceptual ER Model was translated into the Relational Schema (PostgreSQL tables) using SQLAlchemy ORM.

## 1. Inheritance Mapping
We utilized **Joined Table Inheritance** to model `IS-A` relationships in our ERD. This strategy creates base table for the parent entity and separate tables for each child entity, links by foreign key that is also the primary key.

### Person Hierarchy
- **Entities**: `Person` (Parent) -> `Member`, `Trainer`, `Admin` (Children).
- **Mapping**:
    - Table `people`: Contains common attributes (`person_id`, `first_name`, `last_name`, `email`).
    - Table `members`: PK/FK `person_id` references `people.person_id`. Adds `join_date`, `dob`, etc.
    - Table `trainers`: PK/FK `person_id` references `people.person_id`. Adds `specialization`.
    - Table `admins`: PK/FK `person_id` references `people.person_id`. Adds `role`.
- **ORM Implementation**:
    - `Person` class uses `__mapper_args__` with `polymorphic_identity` and `polymorphic_on`.
    - Subclasses (`Member`, `Trainer`) inherit from `Person` and define their specific columns.

### Event Hierarchy
- **Entities**: `Event` (Parent) -> `PTSession`, `ClassSchedule` (Children).
- **Mapping**:
    - Table `events`: Contains common attributes (`event_id`, `start_time`, `end_time`, `room_id`, `trainer_id`).
    - Table `pt_sessions`: PK/FK `event_id` references `events.event_id`. Adds `member_id`, `notes`.
    - Table `class_schedules`: PK/FK `event_id` references `events.event_id`. Adds `class_type_id`.

## 2. Relationship Mapping

### One-to-Many (1:N)
- **Trainer -> Events**: A trainer can have many events.
    - **FK**: `events.trainer_id` references `trainers.person_id`.
    - **ORM**: `Trainer.events = relationship("Event")`.

- **Member -> HealthMetrics**: A member has many health metrics.
    - **FK**: `health_metrics.member_id` references `members.person_id`.
    - **ORM**: `Member.health_metrics = relationship("HealthMetric")`.

- **Room -> Events**: A room hosts many events.
    - **FK**: `events.room_id` references `rooms.room_id`.

### Many-to-Many (M:N)
- **Members <-> ClassSchedules** (via Registration):
    - Modeled as an associative entity `ClassRegistration`.
    - **Table**: `class_registrations`.
    - **FKs**: `member_id` references `members.person_id`, `schedule_id` references `class_schedules.event_id`.
    - **Attributes**: `registration_date`, `status`.

## 3. Strong vs. Weak Entities
- **Strong Entities**: `Person`, `Room`, `ClassType`, `Bill`. Have their own primary keys.
- **Weak Entities**:
    - `BillLineItem`: Existence depends on `Bill`.
    - **Mapping**: Table `bill_line_items` has FK `bill_id` referencing `bills.bill_id`.

## 4. Data Types
- **Strings**: Mapped to `VARCHAR` (e.g., `first_name`, `email`).
- **Numbers**: Mapped to `INTEGER` (IDs) or `DECIMAL` (money).
- **Dates/Times**: Mapped to `TIMESTAMP` (PostgreSQL) for precise scheduling.
