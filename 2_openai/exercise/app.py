from agents import Agent, Runner, trace, function_tool
import asyncio
from dotenv import load_dotenv
from myAgents import agent_weather, agent_travelPlanner, agent_main

load_dotenv(override=True)


async def main():
    with trace("build travel"):
        result = await Runner.run(
            agent_main,
            "אני רוצה לטייל עם אשתי ו2 ילדיי באזור ירושלים ל3 ימים, באזור אוקטובר אנחנו מעדיפים טיולים שקשורים לאוכל ותרבות, טין בעיה של צמחונות או גלוטן, כמו כן אין מקומות ספציפיים שאני מועניין מה אתה ממליץ ומה יהיה מזג האויר",
        )
        print(result.final_output)


asyncio.run(main())
