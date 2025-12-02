# Health and Fitness Club Management System
**COMP 3005 - Database Management Systems**  
**Fall 2025**  
**Instructor:** Abdelghny Orogat  

## Project Overview
This project is a comprehensive **Health and Fitness Club Management System** designed to manage the daily operations of a modern fitness center. It facilitates interactions between three key user roles: **Members**, **Trainers**, and **Administrators**.

Video Demo: [Demo](https://youtu.be/eotEZS9pAkE)

The system is built using **Python** and **SQLAlchemy (ORM)**, backed by a **PostgreSQL** database. It demonstrates advanced database concepts including 3NF normalization , complex relationships, inheritance mapping, and SQL views/triggers.

## Features

### 🏋️ Member Portal
- **User Registration**: Sign up with personal details.
- **Dashboard**: View profile, latest health metrics, and active fitness goals (powered by SQL View).
- **Profile Management**: Update contact info and log new health metrics (Weight, Heart Rate, etc.).
- **Scheduling**: Book Personal Training (PT) sessions with available trainers.

### ⏱️ Trainer Portal
- **Schedule Management**: View upcoming PT sessions and class assignments.
- **Availability**: Set working hours to prevent booking conflicts.
- **Member Search**: Look up member profiles to view their goals and progress.

### 🛠️ Admin Portal
- **Class Management**: Schedule group fitness classes (Yoga, HIIT, etc.) and assign trainers/rooms.
- **Resource Management**: Log maintenance for gym equipment.
- **Billing**: Generate invoices for members (Subscriptions, PT sessions).

## Technology Stack
- **Language**: Python 3.x
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy (Joined Table Inheritance)
- **Driver**: `psycopg2-binary` or `psycopg2` incase binary doesn't work

## Project Structure
```
fitness-club-dbms/
├── docs/               # ER Diagram (erd.puml)
├── models/             # SQLAlchemy ORM Models (Schema Definition)
│   ├── person.py       # Person Hierarchy (Member, Trainer, Admin)
│   ├── event.py        # Event Hierarchy (PTSession, ClassSchedule)
│   └── sql_elements.py # Views, Triggers, Indexes
├── services/           # Business Logic Layer
├── tests/              # Verification Scripts
├── main.py             # CLI Application Entry Point
├── seed_data.py        # Database Seeding Script
└── db_config.py        # Database Configuration
```

## Setup & Installation

1.  **Prerequisites**:
    - Python 3.8+
    - PostgreSQL installed and running.

2.  **Download Zip**:
    Unzip then:
    ```bash
    cd fitness-club-dbms
    ```

3.  **Create Virtual Environment**:
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # Mac/Linux
    source .venv/bin/activate
    ```

4.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

5.  **Configure Database**:
    - Create a database in PostgreSQL (e.g., `fitness_club_db`).
    - Update `db_config.py` or set environment variables with your credentials:
      ```python
      DB_USER = 'postgres'
      DB_PASSWORD = 'yourpassword'
      DB_HOST = 'localhost'
      DB_NAME = 'fitness_club_db'
      ```

## Usage

### 1. Initialize & Seed Database
Populate the database with realistic sample data (Members, Trainers, Classes, etc.):
```bash
python seed_data.py
```
*Note: This script will drop existing tables and recreate the schema.*

### 2. Run the Application
Start the Command Line Interface:
```bash
python main.py
```
Follow the on-screen prompts to log in as a Member, Trainer, or Admin.

### 3. Verification
Run the test scripts to verify the ORM mapping and service logic:
```bash
python -m tests.verify_models
python -m tests.verify_services
```

## Database Design Highlights
- **Inheritance**: Implemented **Joined Table Inheritance** for `Person` (Member, Trainer, Admin) and `Event` (PTSession, ClassSchedule).
- **Advanced SQL**:
    - **View**: `v_member_dashboard` aggregates member profile and latest stats.
    - **Trigger**: `trg_check_trainer_overlap` prevents double-booking trainers.
    - **Index**: `idx_event_trainer_time` optimizes schedule queries.

## Author
- Swet Patel
