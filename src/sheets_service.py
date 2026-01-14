from googleapiclient.discovery import build
from config import SPREADSHEET_ID


def append_to_sheet(creds, rows):
    service = build("sheets", "v4", credentials=creds)

    body = {
        "values": rows
    }

    service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A:E",
        valueInputOption="RAW",
        insertDataOption="INSERT_ROWS",
        body=body
    ).execute()


def get_existing_message_ids(creds):
    service = build("sheets", "v4", credentials=creds)

    result = service.spreadsheets().values().get(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A:A"
    ).execute()

    values = result.get("values", [])
    return {row[0] for row in values[1:] if row}
