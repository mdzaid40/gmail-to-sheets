from src.gmail_service import (
    get_gmail_service,
    fetch_unread_emails,
    mark_as_read,
    get_credentials
)
from src.email_parser import extract_email_data
from src.sheets_service import append_to_sheet, get_existing_message_ids


def main():
    gmail_service = get_gmail_service()
    creds = get_credentials()

    existing_ids = get_existing_message_ids(creds)
    messages = fetch_unread_emails(gmail_service)

    rows = []

    for msg in messages:
        msg_id = msg["id"]
        if msg_id in existing_ids:
            continue

        email = extract_email_data(gmail_service, msg_id)

        rows.append([
            msg_id,
            email["from"],
            email["subject"],
            email["date"],
            email["body"]
        ])

        mark_as_read(gmail_service, msg_id)

    if rows:
        append_to_sheet(creds, rows)
        print(f"{len(rows)} emails added to Google Sheet")
    else:
        print("No new emails to add")


if __name__ == "__main__":
    main()
