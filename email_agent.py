
import markdown
from messenger import send_email, push
import os
from dotenv import load_dotenv

load_dotenv()

USE_EMAIL = os.getenv("USE_EMAIL", "true").lower() == "true"


def send_email_tool(report: str) -> str:
    """Send the complete Markdown research report."""

    if not report or not report.strip():
        raise ValueError("Research report is empty.")

    print("ORIGINAL REPORT LENGTH:", len(report))

    # Convert Markdown into HTML
    html_content = markdown.markdown(
        report,
        extensions=[
            "tables",
            "fenced_code",
            "toc"
        ]
    )

    html_body = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
    </head>
    <body style="
        font-family: Arial, sans-serif;
        line-height: 1.7;
        color: #333333;
        max-width: 850px;
        margin: auto;
        padding: 25px;
    ">
        {html_content}
    </body>
    </html>
    """

    subject = "Your Deep Research Report"

    if USE_EMAIL:
        result = send_email(
            subject,
            report,
            html_body
        )
        print("EMAIL RESULT:", result)
    else:
        push(f"{subject}\n\n{report}")

    return "Complete research report sent successfully."
