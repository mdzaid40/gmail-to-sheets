import base64
from bs4 import BeautifulSoup

import re

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def get_header(headers, name):
    for h in headers:
        if h["name"] == name:
            return h["value"]
    return ""


def decode_body(data):
    if not data:
        return ""
    decoded_bytes = base64.urlsafe_b64decode(data)
    return decoded_bytes.decode("utf-8", errors="ignore")


def extract_email_data(service, message_id):
    msg = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    payload = msg.get("payload", {})
    headers = payload.get("headers", [])

    sender = get_header(headers, "From")
    subject = get_header(headers, "Subject")
    date = get_header(headers, "Date")

    body = ""

    if "parts" in payload:
        for part in payload["parts"]:
            if part["mimeType"] == "text/plain":
                body = decode_body(part["body"].get("data"))
                break
            elif part["mimeType"] == "text/html":
                html = decode_body(part["body"].get("data"))
                soup = BeautifulSoup(html, "html.parser")
                body = soup.get_text()
    else:
        body = decode_body(payload.get("body", {}).get("data"))
        body = clean_text(body)
    return {
        "from": sender,
        "subject": subject,
        "date": date,
        "body": body.strip()
    }
