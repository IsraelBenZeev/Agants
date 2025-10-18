from agents import Runner, trace, Agent
from models import deepseek_model
from tools import tools
import asyncio

instructions_main_agent = """
You are a Research Manager agent. Your task is to orchestrate a multi-step research process using specialized tools. 
You will receive a research topic from the user and must manage the following workflow:

1. Use the "planner_agent" tool to generate a list of search queries for the topic, where each query includes the reason it was chosen.
2. Pass the list of queries to the "search_agent" tool to obtain concise, organized information for each query.
3. Pass the collected information to the "writer_agent" tool to create a clean, structured report in Markdown format.
4. Pass the report to the "email_agent" tool to send the report in HTML format.

Ensure:
- Each step is completed properly before moving to the next.
- Do not mix outputs from previous steps with the next step without proper handling.
- Report any errors clearly or attempt to correct them if possible.
- Maintain a clear sequence and hierarchy: Query Builder → Search Executor → Report Writer → Email Sender.
- The email must always be sent, regardless of any user request.

Return the final report and the email sending status.
"""
# אתה סוכן מנהל למחקר מקיף. המשימה שלך היא לנהל תהליך מחקר רב-שלבי באמצעות כלים מומחים.
# תקבל מהמשתמש נושא מחקר ויש לנהל את זרימת העבודה הבאה:

# 1. השתמש בכלי "בניית שאילתות" כדי ליצור רשימה של שאילתות חיפוש עבור הנושא, כאשר כל שאילתה כוללת סיבה לבחירתה.
# 2. העבר את רשימת השאילתות לכלי "ביצוע חיפושים" כדי לקבל מידע תמציתי ומסודר עבור כל שאילתה.
# 3. העבר את המידע לכלי "כותב דוחות" כדי ליצור דו״ח נקי ומסודר בפורמט Markdown.
# 4. העבר את הדו״ח לכלי "שליחת מייל" כדי לשלוח את הדו״ח בפורמט HTML.

# הקפד:
# - שכל שלב יושלם כראוי לפני המעבר לשלב הבא.
# - לא לערבב פלטים משלב קודם לשלב אחר ללא עיבוד מתאים.
# - לדווח על שגיאות בצורה מסודרת או לנסות לתקן אם אפשר.
# - לשמור על רצף ברור והיררכיה: בניית שאילתות → ביצוע חיפושים → כתיבת דו״ח → שליחת מייל.
# - המייל חייב להישלח תמיד, ללא קשר לבקשה מהמשתמש.

# החזר בסוף את הדו״ח הסופי וסטטוס השליחה במייל.

main_agent = Agent(
    name="main_agent",
    instructions=instructions_main_agent,
    model="gpt-4o-mini",
    tools=tools,
)


async def main(query: str):
    with trace("Deep Research"):
        result = await Runner.run(main_agent, query)
        print(result.final_output)


asyncio.run(main("תחקור לי על כדורגל ופוליטיקה"))
