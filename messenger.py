
from dotenv import load_dotenv
import os
import requests
import resend

load_dotenv()

RESEND_API_KEY = os.getenv("RESEND_API_KEY")
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
RESEND_FROM_EMAIL = os.getenv(
    "RESEND_FROM_EMAIL",
    "onboarding@resend.dev"
)

pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")

pushover_url = "https://api.pushover.net/1/messages.json"


def send_email(subject, text_body, html_body):

    if not RESEND_API_KEY:
        raise ValueError("RESEND_API_KEY is missing")

    if not EMAIL_ADDRESS:
        raise ValueError("EMAIL_ADDRESS is missing")

    resend.api_key = RESEND_API_KEY

    params = {
        "from": RESEND_FROM_EMAIL,
        "to": [EMAIL_ADDRESS],
        "subject": subject,
        "text": text_body,
        "html": html_body,
    }

    try:
        response = resend.Emails.send(params)

        print("EMAIL SENT:", response)

        return response

    except Exception as e:
        print(f"RESEND ERROR: {type(e).__name__}: {e}")
        raise


def push(message):

    if not pushover_user or not pushover_token:
        raise ValueError("Missing Pushover credentials")

    payload = {
        "user": pushover_user,
        "token": pushover_token,
        "message": message
    }

    response = requests.post(
        pushover_url,
        data=payload,
        timeout=30
    )

    response.raise_for_status()

    result = response.json()

    if result.get("status") != 1:
        raise RuntimeError(f"Pushover error: {result}")

    return True
