# Final Project Demo Script (15 Minutes)

**Goal**: Demonstrate all requirements to maximize marks based on the rubric.
**Time Limit**: 15 Minutes.

---

## 1. Introduction & ER Model (approx. 2-3 mins)
**👀 ON SCREEN**: Open `docs/ERD.pdf` (or the image in VS Code).

*   **Say**: "Hello, I am [Your Name]. This is my final project for COMP 3005: The Health and Fitness Club Management System."
*   **Say**: "I'll start with the **Conceptual Database Design**."
*   **Action**: Zoom in on the `Person` entity.
*   **Say**: "We used **Inheritance** to model `Person`. The base `Person` entity holds common attributes like name and email. `Member`, `Trainer`, and `Admin` inherit from it."
*   **Action**: Zoom in on the `Event` entity.
*   **Say**: "Similarly, `Event` is a parent entity for `PTSession` and `ClassSchedule`. This allows us to manage all scheduling in one place."
*   **Action**: Point to `ClassRegistration`.
*   **Say**: "We have a Many-to-Many relationship between Members and Classes via `ClassRegistration`. Trainers have a One-to-Many relationship with Events."

## 2. ORM Mapping & Code Structure (approx. 3 mins)
**👀 ON SCREEN**: Open VS Code.

### A. Person Inheritance
*   **Action**: Open `models/person.py`. Scroll to **Line 6** (`class Person`).
*   **Say**: "We implemented the system using **Python and SQLAlchemy ORM**. Here you can see the **Joined Table Inheritance**."
*   **Action**: Highlight `__mapper_args__` on **Line 11**.
*   **Say**: "The `Person` class defines the polymorphic identity. `Member` inherits from `Person` and maps to a separate table."

### B. Advanced SQL (View & Trigger)
*   **Action**: Open `models/sql_elements.py`.
*   **Action**: Scroll to **Line 5** (`v_member_dashboard`).
*   **Say**: "For the **Advanced SQL** requirement, we used SQLAlchemy's DDL constructs. This is the **SQL View** `v_member_dashboard` which aggregates member stats."
*   **Action**: Scroll to **Line 28** (`trg_check_trainer_overlap`).
*   **Say**: "This is the **PL/pgSQL Trigger** `trg_check_trainer_overlap`. It runs at the database level to prevent double-booking trainers."

## 3. Database Seeding (approx. 1 min)
**👀 ON SCREEN**: Open Terminal in VS Code.

*   **Say**: "To demonstrate the system, I will first populate the database with realistic sample data."
*   **💻 COMMAND**: Type `python seed_data.py` and hit Enter.
*   **Say**: "This script creates 10 members, 4 trainers, classes, and equipment. It also resets the schema."

## 4. Application Walkthrough (approx. 7-8 mins)
**👀 ON SCREEN**: Terminal.

### Scenario A: Member Journey (Registration & Dashboard)
1.  **💻 COMMAND**: Type `python main.py` and hit Enter.
2.  **Action**: Type `1` (Member Login).
3.  **Action**: Type `new` (Register).
    *   **Input**:
        *   First Name: `Alice`
        *   Last Name: `Test`
        *   Email: `alice@test.com`
        *   Password: `123`
        *   Phone: `555-0101`
        *   DOB: `1995-01-01`
        *   Gender: `F`
4.  **Action**: Type `1` (View Dashboard).
    *   **Say**: "Here we see the dashboard. This data is pulled directly from the **SQL View** we defined earlier."
5.  **Action**: Type `3` (Add Health Metric).
    *   Type: `Weight`
    *   Value: `65`
6.  **Action**: Type `1` (View Dashboard) again.
    *   **Say**: "The view updates instantly to show the new weight."

### Scenario B: The Trigger Test (Overlap Prevention)
*   **Say**: "Now I will demonstrate the **SQL Trigger** that prevents double-booking."
1.  **Action**: Type `4` (Book PT Session).
    *   Trainer ID: `1`
    *   Room ID: `1`
    *   Start Time: `2025-12-15 10:00`
    *   **Result**: "Session booked successfully!"
2.  **Action**: Type `4` (Book PT Session) **AGAIN**.
    *   Trainer ID: `1`
    *   Room ID: `1`
    *   Start Time: `2025-12-15 10:00` (**EXACT SAME TIME**)
    *   **Result**: You will see a large red/white error message.
    *   **Say**: "As you can see, the **SQL Trigger** raised an exception and prevented the conflicting schedule."

### Scenario C: Trainer Journey
1.  **Action**: Type `5` (Logout).
2.  **Action**: Type `2` (Trainer Login).
    *   Trainer ID: `1`
3.  **Action**: Type `1` (View Schedule).
    *   **Say**: "Here is the session Alice just booked."
4.  **Action**: Type `3` (Search Member).
    *   Name: `Alice`
    *   **Say**: "Trainers can look up member profiles and goals."

### Scenario D: Admin Journey (Billing)
1.  **Action**: Type `4` (Logout).
2.  **Action**: Type `3` (Admin Login).
    *   Admin ID: `1`
3.  **Action**: Type `3` (Generate Bill).
    *   Member ID: [Look at Alice's ID from before, likely 11]
    *   Description: `Personal Training`
    *   Service Type: `Session`
    *   Amount: `100`
    *   **Say**: "The system generates a bill and stores it in the database."

## 5. Conclusion (approx. 1 min)
*   **Say**: "In summary, the system meets all functional requirements."
*   **Say**: "It uses a normalized 3NF schema, ORM for data access, and enforces business rules via database triggers."
*   **Say**: "Thank you for watching."
