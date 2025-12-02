from sqlalchemy import DDL, event
from models.base import Base
from models.event import Event

# 1. SQL View: Member Dashboard
# Joins members, people, health_metrics, and fitness_goals to provide a summary
view_ddl = DDL("""
CREATE OR REPLACE VIEW v_member_dashboard AS
SELECT 
    m.person_id,
    p.first_name,
    p.last_name,
    m.join_date,
    (SELECT value FROM health_metrics hm WHERE hm.member_id = m.person_id ORDER BY date_recorded DESC LIMIT 1) as last_weight,
    (SELECT description FROM fitness_goals fg WHERE fg.member_id = m.person_id AND status = 'Active' LIMIT 1) as current_goal
FROM members m
JOIN people p ON m.person_id = p.person_id;
""")

# 2. SQL Trigger Function: Prevent Overlapping Trainer Events
# Checks if the trainer has another event overlapping with the new one
trigger_func_ddl = DDL("""
CREATE OR REPLACE FUNCTION fn_check_trainer_overlap()
RETURNS TRIGGER AS $$
BEGIN
    IF EXISTS (
        SELECT 1 FROM events
        WHERE trainer_id = NEW.trainer_id
        AND event_id != NEW.event_id
        AND (
            (start_time <= NEW.start_time AND end_time > NEW.start_time) OR
            (start_time < NEW.end_time AND end_time >= NEW.end_time) OR
            (start_time >= NEW.start_time AND end_time <= NEW.end_time)
        )
    ) THEN
        RAISE EXCEPTION 'Trainer has an overlapping event during this time.';
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;
""")

# 3. SQL Trigger: Attach to Events table
trigger_ddl = DDL("""
CREATE OR REPLACE TRIGGER trg_check_trainer_overlap
BEFORE INSERT OR UPDATE ON events
FOR EACH ROW
EXECUTE FUNCTION fn_check_trainer_overlap();
""")

# 4. SQL Index: Optimize trainer schedule lookups
# Note: We can also define this in the model, but using DDL for explicit requirement
index_ddl = DDL("""
CREATE INDEX IF NOT EXISTS idx_event_trainer_time ON events (trainer_id, start_time);
""")

def register_sql_elements(target, connection, **kw):
    connection.execute(view_ddl)
    connection.execute(trigger_func_ddl)
    connection.execute(trigger_ddl)
    connection.execute(index_ddl)

# Register the listener to create these elements after tables are created
event.listen(Base.metadata, 'after_create', register_sql_elements)
