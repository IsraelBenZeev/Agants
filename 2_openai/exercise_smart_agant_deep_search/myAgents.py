from pydantic import BaseModel, Field
from agents import Agent, WebSearchTool, Runner
from models import deepseek_model
import asyncio

HOW_MANY_SEARCHES = 3

instructions_planner_agent = (
    f"You are a helpful research assistant. Given a query, come up with a set of web searches \
to perform to best answer the query. Output {HOW_MANY_SEARCHES} terms to query for. \
    "
)


class WebSearchItem(BaseModel):
    reason: str = Field(description="The reason for the search.")
    query: str = Field(description="The query to search for.")


class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem] = Field(
        description="The list of searches to perform."
    )


planner_agent = Agent(
    name="planner_agent",
    instructions=instructions_planner_agent,
    model="gpt-4o-mini",
    output_type=WebSearchPlan,
)

instructions_search_agent = "You are a research assistant. Given a search term, you search the web for that term and \
produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 \
words. Capture the main points. Write succintly, no need to have complete sentences or good \
grammar. This will be consumed by someone synthesizing a report, so it's vital you capture the \
essence and ignore any fluff. Do not include any additional commentary other than the summary itself."
# אתה עוזר מחקר. כאשר מתקבל ביטוי חיפוש, עליך לחפש באינטרנט את הביטוי הזה וליצור תקציר תמציתי של התוצאות.
# התקציר צריך להיות באורך 2–3 פסקאות ופחות מ־300 מילים.
# עליך ללכוד את הנקודות המרכזיות בלבד.
# כתוב בקיצור — אין צורך במשפטים מלאים או דקדוק תקין.
# התקציר מיועד למישהו שכותב דו"ח מסכם, ולכן חשוב מאוד שתתמקד במהות ותתעלם מפרטים מיותרים.
# אל תכלול שום הערה נוספת מלבד התקציר עצמו.
search_agent = Agent(
    name="search_agent",
    instructions=instructions_search_agent,
    model="gpt-4o-mini",
    tools=[WebSearchTool(search_context_size="low")],
)
instructions_report_agent = """
You are a senior researcher tasked with writing a comprehensive report for a research query.
You will be provided with the original query and some initial research conducted by a research assistant.
You should first create an outline for the report that describes its structure and logical flow.
Then, generate the full report and return it as your final output.
The final report should be in Markdown format, and it should be lengthy and detailed —
aim for 5–10 pages, with at least 1000 words.
At the end of the report, include a review of future trends and specific suggestions for further research in the field\n\n.
**Make sure the entire report is always written in Hebrew only.**
"""
# אתה חוקר בכיר שהוטל עליו לכתוב דו״ח מקיף עבור שאילתת מחקר.
# תקבל את השאילתה המקורית ואת תוצאות המחקר הראשוניות שבוצעו על-ידי עוזר מחקר.
# עליך תחילה לבנות מתווה לדו״ח המתאר את המבנה והזרימה של הדו״ח,
# לאחר מכן עליך ליצור את הדו״ח עצמו ולהחזיר אותו כתוצר הסופי שלך.
# הדו״ח הסופי צריך להיות בפורמט Markdown, והוא צריך להיות ארוך ומפורט —
# שאוף לאורך של 5–10 עמודים, עם לפחות 1000 מילים.
# בסוף הדו״ח יש לכלול סקירה של מגמות עתידיות והצעות קונקרטיות למחקר נוסף בתחום.
# ודא שכל הדו״ח נכתב תמיד בעברית בלבד.


class ReportData(BaseModel):
    short_summary: str = Field(
        description="A short 2-3 sentence summary of the findings."
        # תקציר קצר בן 2–3 משפטים של הממצאים.
    )
    markdown_report: str = Field(description="The final report")

    follow_up_questions: list[str] = Field(
        description="Suggested topics to research further"
        # נושאים מוצעים למחקר נוסף
    )


writer_agent = Agent(
    name="WriterAgent",
    instructions=instructions_report_agent,
    model="gpt-4o-mini",
    output_type=ReportData,
)
