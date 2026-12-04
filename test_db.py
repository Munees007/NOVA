import db

conn = db.TasksDB()

task_id = conn.create_task(
    title="Learn Python",
    description="Practice AI agent development",
    priority="high"
)

print("Created Task ID:", task_id)

reminder_id = conn.create_reminder(
    task_id,
    "Time to learn Python!",
    "2026-11-19 20:00:00"
)

print("Created Reminder ID:", reminder_id)

print("\nAll Tasks:")
print(conn.get_tasks())

print("\nAll Reminders:")
print(conn.get_reminders())

conn.close()