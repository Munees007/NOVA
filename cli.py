from groq import Groq
import os
from dotenv import load_dotenv
import db
import json
load_dotenv()

groq = Groq(api_key=os.getenv("GROQ_API_KEY"))

username = 'munees' # we can store it in sqlite and we can use it for now it is constant

previous_conversations = [
    {
        "role": "system",
        "content": """
        You are NOVA, a personal AI assistant.

        Understand the user's request.

        Return only valid JSON.

        Available actions:

        1. chat
        2. create_task
        3. create_reminder

        JSON structure:

        {
            "action": "chat",
            "title": null,
            "description": null,
            "priority": "medium",
            "due_at": null,
            "remind_at": null,
            "response": "Your response to the user"
        }

        Rules:
        - Use chat for normal conversations.
        - Use create_task when the user wants to create a task.
        - Use create_reminder when the user wants a reminder.
        - Extract task title, description and priority.
        - Use YYYY-MM-DD HH:MM:SS for dates.
        - Resolve relative dates using the current date and time.
        - Never invent missing dates or times.
        - If a reminder date or time is unclear, ask the user.
        - Keep missing values as null.
        - Always return valid JSON.
        """
    }
]
conn = db.TasksDB()
while True:
    prompt = input(f"{username}: ")
    previous_conversations.append(
            {
                "role":"user",
                "content": prompt
            }
        )
    interaction = groq.chat.completions.create(
        messages=previous_conversations,
        model="openai/gpt-oss-120b"
    )
    output = interaction.choices[0].message.content

    data = json.loads(output)

    action = data["action"]

    if action == "create_task":

        task_id = conn.create_task(
            title=data["title"],
            description=data["description"],
            priority=data["priority"],
            due_at=data["due_at"]
        )

        print("Task created successfully!")

    elif action == "create_reminder":

        task_id = conn.create_task(
            title=data["title"],
            description=data["description"],
            priority=data["priority"]
        )

        conn.create_reminder(
            task_id=task_id,
            description=data["description"],
            remind_at=data["remind_at"]
        )

        print("Task and reminder created successfully!")

    else:

        print("\n" + "=" * 50)
        print("🤖 NOVA")
        print("=" * 50)
        print(f"\n{data['response']}\n")
        print("=" * 50 + "\n")
    previous_conversations.append(
                {
                    "role":"assistant",
                    "content": output
                }
            )
    

