# Project Assumptions

The following assumptions were made during the design and implementation of the Health and Fitness Club Management System to clarify requirement and define scope.

## 1. Business Rules
- **Trainer Availability**: A trainer cant be in two places at once. This is stricly enforced by the `trg_check_trainer_overlap` trigger in the database.
- **Room Capacity**: While rooms have a `max_capacity`, strict enforcement for *every* booking is managed at the application level.
- **Payments**: The system simulates payment processing. I assuming all generated bills are eventually paid. The `Payment` entity tracks transactions.

## 2. User Roles & Security
- **Email Uniqueness**: Email addresses are unique across all users types (`Person` table constraint). A Member cannot use the same email to register as Trainer.
- **Authentication**: Passwords are stored as hashes (stored as passwordhash, but actual hash conversion not implemented). We assume a secure login mechanism wraps the `MemberService.login` logic.

## 3. Scheduling
- **Class Duration**: Classes have default duration defined in `ClassType`, but the `ClassSchedule` entity allows for specific start and end times, effectively overriding the default when necessary.
- **PT Sessions**: Personal Training sessions are 1-on-1. The system links one `Member` to one `Trainer` per session.

## 4. Data Scope
- **Health Metrics**: We assume metrics like "Weight" and "Heart Rate" are recorded periodically. The system stores a history of these values, not just the current one.
- **Equipment**: Equipment is assigned to a specific room. Maintenance logs track the history of repairs for specific pieces of equipment.

## 5. Technical Assumptions
- **Database**: The system runs on PostgreSQL. The SQL dialect used for DDL and Triggers (PL/pgSQL) is specific to Postgres.
- **ORM**: SQLAlchemy is the primary method for database interaction. Direct SQL is used only for specific advanced features (Views/Triggers) as permitted by requirements.
