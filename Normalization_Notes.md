# Normalization Notes

This document details the normalization process applied to the database schema to ensure it meets the **3NF form**, minimizing redundancy and ensuring data's integrity.

## 1. First Normal Form (1NF)
**Requirement**: Atomic values, no repeating groups, unique column names.
- **Implementation**:
    - All attributes contain atomic values (e.g., `first_name` and `last_name` are separate).
    - No repeating groups (e.g., instead of a list of `skills` in the Trainer table, we would use a separate table if needed, though currently `specialization` is a single value).
    - All tables have a primary key (`person_id`, `event_id`, etc.).

## 2. Second Normal Form (2NF)
**Requirement**: 1NF + No partial dependencies (all non-key attributes depend on the *entire* primary key).
- **Implementation**:
    - Most tables have a single-column primary key (Surrogate Keys like `person_id`), which automatically satisfies 2NF as there are no composite keys to have partial dependencies on.
    - **Associative Entities**: For `ClassRegistration` (Member + Schedule), the attributes `registration_date` and `status` depend on the specific pair of (Member, Schedule), or the surrogate key `registration_id`.

## 3. Third Normal Form (3NF)
**Requirement**: 2NF + No transitive dependencies (non-key attributes depend *only* on the primary key).
- **Implementation**:
    - **Class Schedules**:
        - *Problem*: If we stored `class_name` and `default_duration` directly in `class_schedules`, they would depend on the type of class, not the specific schedule instance.
        - *Solution*: Extracted `ClassType` entity (`class_types` table). `class_schedules` only references `class_type_id`.
    - **Equipment**:
        - Equipment is located in a `Room`. We store `room_id` in the `equipment` table. We do *not* store `room_capacity` in the `equipment` table, as that depends on the Room, not the Equipment.
    - **Addresses**:
        - Currently, we store simple contact info. If we had `city` and `zip_code`, we would ensure `city` depends on `zip_code` (transitive). In our current scope, we kept member attributes direct and relevant.

## Summary of Normalized Tables
- **People**: Stores only personal identity info.
- **Members**: Stores only member-specific info (join date).
- **Trainers**: Stores only trainer-specific info.
- **Events**: Stores time and location.
- **PTSessions**: Stores session-specific details (notes).
- **ClassSchedules**: Stores class-specific links (Class Type).

By adhering to 3NF, we avoid update anomalies (e.g., changing a class description in one place updates it everywhere) and save storage space.
