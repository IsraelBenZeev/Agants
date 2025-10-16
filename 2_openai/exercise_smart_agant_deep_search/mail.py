from agents import Agent, function_tool
from typing import Dict
import sendgrid
from sendgrid.helpers.mail import Mail, Email, To, Content
from sendgrid import SendGridAPIClient
from dotenv import load_dotenv
import os
from sendgrid.helpers.mail import Mail
from models import deepseek_model

load_dotenv(override=True)


@function_tool
def send_email(subject: str, html_body: str) -> Dict[str, str]:
    """Send out an email with the given subject and HTML body"""
    # שלח אימייל עם הנושא הנתון וגוף ההודעה בפורמט HTML
    sg = sendgrid.SendGridAPIClient(api_key=os.environ.get("SENDGRID_API_KEY"))
    from_email = Email("i0548542122@gmail.com")  # Change this to your verified email
    to_email = To("i0548542122@gmail.com")  # Change this to your email
    content = Content("text/html", html_body)
    mail = Mail(from_email, to_email, subject, content).get()
    response = sg.client.mail.send.post(request_body=mail)
    return {"status": "success"}


instructions_email_agent = """You are able to send a nicely formatted HTML email based on a detailed report.
You will be provided with a detailed report. You should use your tool to send one email, providing the 
report converted into clean, well presented HTML with an appropriate subject line."""
# אתה מסוגל לשלוח אימייל מעוצב היטב בפורמט HTML המבוסס על דוח מפורט.
# תקבל דוח מפורט, ועליך להשתמש בכלי שלך כדי לשלוח אימייל אחד, שבו הדוח מומר ל־HTML נקי ומוצג היטב, עם שורת נושא מתאימה



email_agent = Agent(
    name="Email agent",
    instructions=instructions_email_agent,
    tools=[send_email],
    model=deepseek_model,
)

