import os
import base64

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from email import policy
from email.parser import BytesParser


SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

def get_gmail_service():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES,
        )

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES,
            )

            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    service = build(
        "gmail",
        "v1",
        credentials=creds,
    )

    return service


def search_emails(query: str, max_results: int = 10):
    service = get_gmail_service()

    results = (
        service.users()
        .messages()
        .list(
            userId="me",
            q=query,
            maxResults=max_results,
        )
        .execute()
    )

    messages = results.get("messages", [])

    return messages


def read_email(message_id: str):
    service = get_gmail_service()

    message = (
        service.users()
        .messages()
        .get(
            userId="me",
            id=message_id,
            format="raw",
        )
        .execute()
    )

    raw_data = message["raw"]

    raw_data += "=" * (-len(raw_data) % 4)

    decoded_email = base64.urlsafe_b64decode(raw_data)

    parsed_email = BytesParser(
        policy=policy.default
    ).parsebytes(decoded_email)

    body_part = parsed_email.get_body(
        preferencelist=("plain", "html")
    )

    body = ""

    if body_part:
        body = body_part.get_content()

    return {
        "id": message_id,
        "from": parsed_email.get("From", ""),
        "subject": parsed_email.get("Subject", ""),
        "date": parsed_email.get("Date", ""),
        "body": body,
    }





if __name__ == "__main__":

    emails = search_emails("is:unread", 1)

    if emails:
        email = read_email(emails[0]["id"])
        
    print(email)