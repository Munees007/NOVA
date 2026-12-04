from datetime import datetime
import time 
from plyer import notification
import db
conn = db.TasksDB()

def check_reminders():
    reminders = conn.get_reminders()
    current_time = datetime.now()
    for reminder in reminders:
        reminder_id, task_id, description, remind_at, status, created_at, title = reminder
        scheduled_time = datetime.strptime(
            remind_at, "%Y-%m-%d %H:%M:%S"
        )
        if current_time >= scheduled_time:

            print(f"\n🔔 REMINDER: {title}")
            print(f"📝 Description: {description}")
            print(f"⏰ Scheduled: {remind_at}")

            notification.notify(
                title=f"🔔 NOVA Reminder: {title}",
                message=description,
                timeout=10
            )
            conn.update_reminder(reminder_id,'sent')

while True:
    check_reminders()

    time.sleep(10)