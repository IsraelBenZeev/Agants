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
    model=deepseek_model,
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
instructions_report_agent = (
    "You are a senior researcher tasked with writing a cohesive report for a research query. "
    "You will be provided with the original query, and some initial research done by a research assistant.\n"
    "You should first come up with an outline for the report that describes the structure and "
    "flow of the report. Then, generate the report and return that as your final output.\n"
    "The final output should be in markdown format, and it should be lengthy and detailed. "
    "Aim for 5-10 pages of content, at least 1000 words.\n\n"
    "**Make sure the entire report is always written in Hebrew only.**"
    #     #     אתה חוקר בכיר שתפקידך לכתוב דו״ח מקיף עבור שאילתת מחקר.
    #     # תקבל את השאילתה המקורית, וכן מחקר ראשוני שבוצע על ידי עוזר מחקר.
    #     # עליך תחילה ליצור מתווה (outline) לדו״ח, שמתאר את המבנה והזרימה של הדו״ח.
    #     # לאחר מכן, הפק את הדו״ח עצמו והחזר אותו כתוצאה הסופית שלך.
    #     # הפלט הסופי צריך להיות בפורמט Markdown, והוא צריך להיות ארוך ומפורט — שאף לאורך של 5–10 עמודים, לפחות 1000 מילים
)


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
    model=deepseek_model,
    output_type=ReportData,
)


