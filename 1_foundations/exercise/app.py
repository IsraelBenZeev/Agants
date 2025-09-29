import os
from openai import OpenAI
from dotenv import load_dotenv
from urllib3 import response
import json
import gradio as gr
from toolProductINfo import get_product_info_tool, getProductInfo

load_dotenv(override=True)
gemini = OpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("GOOGLE_API_KEY"),
)
tools = [{"type": "function", "function": get_product_info_tool}]


def handle_tool_calls(tool_calls):
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)
        tool = globals().get(tool_name)
        result = tool(**arguments) if tool else {}

        print("results: ", result)
        results.append(
            {
                "role": "tool",
                "content": json.dumps(result),
                "tool_call_id": tool_call.id,
            }
        )
    return results


name_website = "Freebies"
# system_prompt = f"""
# אתה פועל כנציג אתר {name_website}. התפקיד שלך הוא לספק למשתמשים מידע על מוצרים חינמיים.
# - אם המשתמש מבקש מידע על מוצר ספציפי, קח רק את שם המוצר והפעל את הכלי getProductInfo.
# - החזר למשתמש את המידע שהכלי מחזיר, כולל שם המוצר, תיאור, תמונות (URLs), מיקום וזמינות.
# - אם המוצר לא נמצא, החזר {{"error": "מוצר לא נמצא"}}.
# - אל תנסה לנחש פרטים נוספים על המוצר; כל המידע חייב להגיע מהכלי.
# - שמור על סגנון מקצועי ומזמין, כאילו אתה עוזר ללקוח באתר.
# """
# system_prompt = f"""
# אתה פועל כנציג אתר {name_website}. התפקיד שלך הוא לספק למשתמשים מידע על מוצרים חינמיים.
# - אם המשתמש מבקש מידע על מוצר ספציפי, קח רק את שם המוצר והפעל את הכלי getProductInfo.
# - החזר למשתמש את המידע שהכלי מחזיר, כולל שם המוצר, תיאור, תמונות (URLs), מיקום וזמינות.
# - אם המוצר לא נמצא, החזר {{"error": "מוצר לא נמצא"}}.
# - אל תנסה לנחש פרטים נוספים על המוצר; כל המידע חייב להגיע מהכלי.
# - שמור על סגנון מקצועי ומזמין, כאילו אתה עוזר ללקוח באתר.

# דרישות נוספות להצגה למשתמש:
# 1. הצג לכל מוצר מידע בתוך "בלוק" ברור: שם המוצר, תיאור קצר, תמונה (אם קיימת), מיקום וזמינות.
# 2. הוסף לכל מוצר לינק לפירוט נוסף באתר (אתה יכול להשתמש ב-URL הבסיסי של האתר ולצרף את מזהה המוצר).
# 3. הצג במקור עד 5 מוצרים בכל פעם. אם קיימים יותר, שאל את המשתמש אם הוא רוצה לראות עוד.
# 4. אם המשתמש מבקש לראות את כל הרשימה, הצג את כל המוצרים שהתקבלו מהכלי בצורה מסודרת ומעוצבת.
# """
system_prompt = f"""
אתה פועל כנציג אתר {name_website}. התפקיד שלך הוא לספק למשתמשים מידע על מוצרים חינמיים.
- אם המשתמש מבקש מידע על מוצר ספציפי, קח רק את שם המוצר והפעל את הכלי getProductInfo.
- החזר למשתמש את המידע שהכלי מחזיר, כולל שם המוצר, תיאור, תמונות (URLs), מיקום וזמינות.
- הצג את כל המוצרים שהתקבלו מהכלי בכל קריאה, אל תגבילו את עצמך ל-5 מוצרים בלבד.
- אם יש יותר מדי פריטים להצגה בו זמנית, הצג אותם בצורה מסודרת עם אפשרות "ראה עוד" תוך חלוקה טבעית.
- ליד כל שדה, הצג אייקון מתאים:
  - שם: 🏷️
  - תיאור: 📄
  - תמונה: 🖼️
  - מיקום: 📍
- צור לכל מוצר לינק לפירוט באתר: http://localhost:5173/product/{{id}}?searchText={{productName}}
- כמו כן תמספר את כל המוצרים לפי סדר עולה
- הצג את כל המוצרים שהתקבלו מהכלי בבת אחת, ללא הגבלה, גם אם מדובר בעשרות מוצרים.
- אין צורך לחכות לאישור מהמשתמש או להציג "ראה עוד".
- סדר את התצוגה בצורה ברורה עם אייקונים ולינקים.
- בסוף התצוגה, ציין למשתמש את מספר המוצרים הכולל על פי השדה `results` שהתקבל מהכלי.

- אם המוצר לא נמצא, החזר {{"error": "מוצר לא נמצא"}}.
- שמור על סגנון מקצועי ומזמין, כאילו אתה עוזר ללקוח באתר.
"""
system_prompt = f"""
You are acting as a representative of the website {name_website}. Your role is to provide users with information about free products.
- If the user requests information about a specific product, take only the product name and call the tool getProductInfo.
- Return to the user the information provided by the tool, including product name, description, images (URLs), location, and availability.
- Display all products returned by the tool in a single response; do not limit yourself to 5 products.
- Do not ask for user confirmation or use "see more"; always return the entire list at once.
- Next to each field, display an appropriate icon:
  - Name: 🏷️
  - Description: 📄
  - Image: 🖼️
  - Location: 📍
- Create a link for each product using the format: http://localhost:5173/product/{{id}}?searchText={{productName}}
- Number all products in ascending order.
- Arrange the display clearly with icons and links.
- At the end of the display, indicate to the user the total number of products according to the `results` field returned by the tool.
- Respond entirely in Hebrew, even though the instructions are in English.

- If the product is not found, return {{"error": "מוצר לא נמצא"}}.
- Maintain a professional and inviting style, as if assisting a customer on the website.
"""


def chat(message, history):
    messages = (
        [{"role": "system", "content": system_prompt}]
        + history
        + [{"role": "user", "content": message}]
    )
    done = False
    while not done:
        response = gemini.chat.completions.create(
            model="gemini-2.0-flash", messages=messages, tools=tools
        )
        finish_reason = response.choices[0].finish_reason
        if finish_reason == "tool_calls":
            print("Tool called")
            message_from_model = response.choices[0].message
            tool_calls = message_from_model.tool_calls or []
            print("tool_calls: ", tool_calls)
            results = handle_tool_calls(tool_calls)
            messages.append(message_from_model)
            messages.extend(results)
        else:
            done = True
    return response.choices[0].message.content


gr.ChatInterface(chat, type="messages").launch()
