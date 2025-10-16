from agents import Runner, trace, Agent
from models import deepseek_model
from myAgents import planner_agent, search_agent, writer_agent
from mail import email_agent
import asyncio

tools = []

description_planner_tool = """
Creates a structured web search plan for a given topic.

Use this tool when you need to generate several related search queries for deeper online research.
Input:
  - topic (str): The subject or question to research.
Output:
  - A WebSearchPlan object containing a list of WebSearchItem entries.
Each WebSearchItem includes:
  - reason (str): Why this particular search is useful.
  - query (str): The exact search query string.
Note: This tool only generates the plan; it does not perform the web searches.
"""
# יוצר תכנית חיפוש מסודרת לנושא נתון.
# השתמש בכלי זה כאשר יש צורך לבנות מספר שאילתות חיפוש קשורות למחקר מקוון מעמיק.
# קלט:
#   - topic (str): הנושא או השאלה למחקר.
# פלט:
#   - אובייקט מסוג WebSearchPlan המכיל רשימה של WebSearchItem.
# כל WebSearchItem כולל:
#   - reason (str): הסיבה לביצוע החיפוש.
#   - query (str): מחרוזת החיפוש לביצוע בפועל.
# שימו לב: הכלי יוצר רק את התכנית ואינו מבצע את החיפושים בפועל.

planner_tool = planner_agent.as_tool(
    tool_name="planner_agent", tool_description=description_planner_tool
)
tools.append(planner_tool)
description_search_tool = """
Searches the web for a given query and produces a short, focused summary of the findings.
Use this tool when you have a specific search query and need a concise 2–3 paragraph summary of the main points found online.
Input:
  - query (str): The search phrase or question to look up.
Output:
  - summary (str): A concise summary (under 300 words) capturing the main findings without extra commentary or opinions.
Notes:
  - The summary should focus only on key facts and insights.
  - This tool performs the search and returns the summarized results.

"""
# מבצע חיפוש באינטרנט עבור ביטוי נתון ומחזיר תקציר תמציתי של הממצאים.
# השתמש בכלי זה כאשר יש לך ביטוי חיפוש מסוים ואתה צריך סיכום קצר (2–3 פסקאות) של הנקודות העיקריות שנמצאו ברשת.
# קלט:
#   - query (str): ביטוי או שאלה לחיפוש.
# פלט:
#   - summary (str): תקציר תמציתי (עד 300 מילים) המתמקד בעיקרי הדברים, ללא דעות או הערות נוספות.
# הערות:
#   - הסיכום צריך להתמקד רק בעובדות ובתובנות המרכזיות.
#   - הכלי מבצע את החיפוש בפועל ומחזיר את תמצית התוצאות.


search_tool = search_agent.as_tool(
    tool_name="search_agent", tool_description=description_search_tool
)
tools.append(search_tool)
description_writer_tool = """
Generates a detailed research report in Hebrew based on an initial research query and preliminary research.
Use this tool when you need a comprehensive, structured report derived from a research query.
Input:
  - query (str): The main research question or topic.
  - preliminary_research (str or list of str): Initial findings provided by a research assistant.
Output:
  - ReportData object containing:
      - short_summary (str): A brief 2–3 sentence summary of the findings.
      - markdown_report (str): The full, detailed report in Markdown format (5–10 pages, at least 1000 words).
      - follow_up_questions (list of str): Suggested topics for further research.
Notes:
  - The final report must be written entirely in Hebrew.
  - Ensure the report has a clear structure, starting with an outline and following a logical flow.
"""
# מפיק דו״ח מחקר מפורט בעברית על בסיס שאילתת מחקר ומחקר ראשוני.
# השתמש בכלי זה כאשר יש צורך בדו״ח מקיף ומסודר שמבוסס על שאילתת מחקר.
# קלט:
#   - query (str): השאלה או הנושא המרכזי למחקר.
#   - preliminary_research (str או רשימה של str): ממצאים ראשוניים שנמסרו על ידי עוזר מחקר.
# פלט:
#   - אובייקט מסוג ReportData הכולל:
#       - short_summary (str): תקציר קצר בן 2–3 משפטים של הממצאים.
#       - markdown_report (str): הדו״ח המלא והמפוספס בפורמט Markdown (5–10 עמודים, לפחות 1000 מילים).
#       - follow_up_questions (list[str]): נושאים מוצעים למחקר נוסף.
# הערות:
#   - הדו״ח הסופי חייב להיות כתוב כולו בעברית.
#   - הקפד על מבנה ברור, כולל מתווה והקפדה על זרימה לוגית.
writer_tool = search_agent.as_tool(
    tool_name="writer_agent", tool_description=description_writer_tool
)
tools.append(writer_tool)
description_email_tool = """
Sends a nicely formatted HTML email based on a detailed report.
Use this tool when you have a fully prepared report that should be sent via email.
Input:
  - subject (str): The subject line for the email.
  - html_body (str): The HTML content of the email, containing the report.
Output:
  - A dictionary with a status field:
      - "status": "success" if the email was sent successfully, otherwise "failed".
Notes:
  - This tool actually sends the email; it does not only generate the content.
  - Ensure the HTML is clean, well-formatted, and presents the report clearly.
"""
# שולח אימייל HTML מעוצב היטב המבוסס על דוח מפורט.
# השתמש בכלי זה כאשר יש דוח מוכן שצריך לשלוח במייל.
# קלט:
#   - subject (str): שורת הנושא של המייל.
#   - html_body (str): תוכן המייל בפורמט HTML, הכולל את הדוח.
# פלט:
#   - מילון עם שדה status:
#       - "status": "success" אם המייל נשלח בהצלחה, אחרת "failed".
# הערות:
#   - הכלי שולח את האימייל בפועל; אינו רק יוצר תוכן.
#   - הקפד שהתוכן בפורמט HTML נקי ומוצג היטב.

email_tool = email_agent.as_tool(
    tool_name="email_agent", tool_description=description_email_tool
)
tools.append(email_tool)
print(tools)
