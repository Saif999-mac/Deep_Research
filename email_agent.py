
from agents import Agent, function_tool
from messenger import send_email, push
import os
import traceback
from dotenv import load_dotenv

from models import email_model, email_model_settings

load_dotenv()

USE_EMAIL = os.getenv("USE_EMAIL", "true").lower() == "true"


@function_tool
def send_email_tool(
    subject: str,
    text_body: str,
    html_body: str
) -> str:
    """Send an email with the given subject and body."""

    try:
        print("EMAIL TOOL STARTED")
        print("USE_EMAIL:", USE_EMAIL)
        print("Subject:", subject)

        if USE_EMAIL:
            result = send_email(subject, text_body, html_body)
            print("SEND EMAIL RESULT:", result)
        else:
            result = push(f"Subject: {subject}\n\n{text_body}")
            print("PUSH RESULT:", result)

        return "Email sending function completed successfully."

    except Exception as e:
        print("EMAIL SENDING FAILED")
        traceback.print_exc()

        raise RuntimeError(
            f"Email sending failed: {type(e).__name__}: {e}"
        ) from e


INSTRUCTIONS = """
You are provided with a detailed report.

Use your tool to send an email, converting the report into
a clean, well-presented HTML email with an appropriate subject line.
"""

email_agent = Agent(
    name="Email Agent",
    instructions=INSTRUCTIONS,
    tools=[send_email_tool],
    model=email_model,
    model_settings=email_model_settings
)
