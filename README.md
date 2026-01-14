Gmail to Google Sheets Automation (Python)

Name: Md Zaid

This project reads real unread emails from my Gmail inbox and saves them into a Google Sheet using Python.
The script runs safely using Google OAuth, avoids duplicates, and only processes new emails.

What does this project do?

In simple words:

It connects to my Gmail account

Reads unread emails from Inbox

Extracts:

Sender

Subject

Date & time

Email body (plain text)

Saves this data into Google Sheets

Marks emails as read

If the script runs again, it does not add duplicate emails

Why I built it like this?

This project is designed like a real-world automation:

No hardcoded passwords

No unsafe API keys

Uses OAuth login (same as real apps)

Processes emails in small batches

Keeps track of already processed emails

 Project Architecture (High Level)
Gmail (Unread Emails)
        ↓
   Gmail API
        ↓
 Python Script
        ↓
 Email Parsing
        ↓
 Google Sheets API
        ↓
 Google Sheet (New Rows)

Project Structure
gmail-to-sheets/
│
├── src/
│   ├── gmail_service.py      # Gmail OAuth & email fetching
│   ├── email_parser.py       # Extract sender, subject, date, body
│   ├── sheets_service.py     # Google Sheets operations
│   └── main.py               # Main workflow
│
├── credentials/
│   └── credentials.json      # OAuth file (not committed)
│
├── proof/                    # Screenshots & video
├── config.py
├── requirements.txt
├── .gitignore
└── README.md

OAuth Authentication (How login works)

This project uses OAuth 2.0 (Desktop App).

Flow:

First run opens browser

Google asks for permission

After approval, a token.json file is created

Next runs reuse this token (no login again)

Why OAuth?

No password stored

Same method used by real Gmail apps

Secure and recommended by Google

Email Selection Logic

The script reads:

Inbox emails

Unread emails only

This means:

Already read emails are ignored

Archived emails are ignored

Gmail categories like Primary, Social, Promotions are all part of Inbox, so mixed emails are expected.

This matches the assignment requirement exactly.

What data is stored in Google Sheets?

Each email becomes one row:

Column	Description
MessageID	Unique Gmail message ID
From	Sender email
Subject	Email subject
Date	Received date & time
Content	Email body (plain text)
How duplicate emails are prevented

Each Gmail email has a unique Message ID.

Logic used:

Message IDs already stored in the Sheet are read first

If an email ID already exists, it is skipped

Only new emails are added

This ensures:

No duplicate rows

Script can run multiple times safely

State Persistence (Important)

This project does not use a separate database.

Instead:

The Google Sheet itself stores the processed Message IDs

This acts as the source of truth

Even if the local system changes, duplicates are still avoided

This approach is simple, reliable, and easy to explain.

Why only a few emails are added even if Gmail has many?

Reason:

Only unread emails are processed

Emails are processed in small batches

This is intentional and professional:

Prevents API quota issues

Avoids heavy load

Matches real production systems

 Challenges I faced
1. OAuth setup confusion

Google’s new UI does not clearly show “External” option initially.
Solution: It is now under the Audience section after clicking “Get Started”.

2. Python import errors

Running scripts from src/ caused module path issues.
Solution: Running the project using:

python -m src.main

3. HTML email body noise

Many emails are HTML-based and messy.
Solution: Converted HTML to plain text and cleaned extra spaces.

 Limitations

Only unread inbox emails are processed

Attachments are not handled

Very large inboxes are processed in batches

Some marketing emails still contain extra text (expected)

 Optional Improvements (Future)

Filter only Primary emails

Exclude no-reply emails

Add email labels as a column

Add logging

Dockerize the project

Proof of Execution

Screenshots included:

Gmail inbox with unread emails

Google Sheet with populated rows

OAuth consent screen

A short video is also included explaining:

Project flow

Duplicate handling

What happens on second run

🏁 Final Note

This project is built to show:

API understanding

Secure authentication

Clean structure

Real-world automation thinking

No shortcuts were taken, and all requirements were followed carefully.