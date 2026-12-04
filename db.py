import sqlite3

class TasksDB:

    def __init__(self):
        self.conn = sqlite3.connect("nova.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("PRAGMA foreign_keys = ON")
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                priority TEXT DEFAULT 'medium',
                status TEXT DEFAULT 'pending',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                due_at DATETIME
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS reminders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER NOT NULL,
                description TEXT,
                remind_at DATETIME NOT NULL,
                status TEXT DEFAULT 'pending',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (task_id) REFERENCES tasks(id)
                    ON DELETE CASCADE
            )
        """)

        self.conn.commit()

    # TASKS

    def create_task(self, title, description=None,
                    priority="medium", due_at=None):
        self.cursor.execute("""
            INSERT INTO tasks (title, description, priority, due_at)
            VALUES (?, ?, ?, ?)
        """, (title, description, priority, due_at))

        self.conn.commit()
        return self.cursor.lastrowid

    def get_tasks(self):
        self.cursor.execute("SELECT * FROM tasks")
        return self.cursor.fetchall()

    def update_task(self, task_id, status):
        self.cursor.execute("""
            UPDATE tasks SET status = ? WHERE id = ?
        """, (status, task_id))
        self.conn.commit()

    def delete_task(self, task_id):
        self.cursor.execute(
            "DELETE FROM tasks WHERE id = ?", (task_id,)
        )
        self.conn.commit()

    # REMINDERS

    def create_reminder(self, task_id, description, remind_at):
        self.cursor.execute("""
            INSERT INTO reminders (task_id, description, remind_at)
            VALUES (?, ?, ?)
        """, (task_id, description, remind_at))

        self.conn.commit()
        return self.cursor.lastrowid

    def get_reminders(self):
        self.cursor.execute("""
            SELECT reminders.*, tasks.title
            FROM reminders
            JOIN tasks ON reminders.task_id = tasks.id
            WHERE reminders.status = 'pending'
            ORDER BY reminders.remind_at
        """)
        return self.cursor.fetchall()

    def update_reminder(self, reminder_id, status):
        self.cursor.execute("""
            UPDATE reminders SET status = ? WHERE id = ?
        """, (status, reminder_id))
        self.conn.commit()

    def delete_reminder(self, reminder_id):
        self.cursor.execute(
            "DELETE FROM reminders WHERE id = ?", (reminder_id,)
        )
        self.conn.commit()

    def close(self):
        self.conn.close()
