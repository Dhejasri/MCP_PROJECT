from mcp.server.fastmcp import FastMCP
import os
import imaplib
import ssl
import email
from email import policy
from pathlib import Path
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage
from email.utils import getaddresses, make_msgid

mcp = FastMCP("GmailMCP")
load_dotenv(Path(__file__).resolve().parent / ".env")

GMAIL_EMAIL = os.getenv("GMAIL_EMAIL")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")

IMAP_HOST = os.getenv("IMAP_HOST", "imap.gmail.com")
IMAP_PORT = int(os.getenv("IMAP_PORT", "993"))

SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "465"))


def connect_gmail():

    if not GMAIL_EMAIL or not GMAIL_APP_PASSWORD:
        raise ValueError("Gmail credentials are missing")

    mail = imaplib.IMAP4_SSL(
        IMAP_HOST,
        IMAP_PORT,
        ssl_context=ssl.create_default_context()
    )

    mail.login(GMAIL_EMAIL, GMAIL_APP_PASSWORD)

    return mail

@mcp.tool()
def list_unread_emails(limit: int = 5):
    """Retrieve the latest unread emails from Gmail."""

    if not 1 <= limit <= 20:
        raise ValueError("Limit must be between 1 and 20")

    emails = []

    with connect_gmail() as mail:

        status, _ = mail.select("INBOX", readonly=True)

        if status != "OK":
            raise RuntimeError("Cannot open inbox")

        status, data = mail.uid("search", None, "UNSEEN")

        if status != "OK":
            raise RuntimeError("Email search failed")

        email_ids = data[0].split()

        for email_id in email_ids[-limit:][::-1]:

            status, msg_data = mail.uid(
                "fetch",
                email_id,
                "(BODY.PEEK[])"
            )

            if status != "OK":
                continue

            raw_email = next(
                (
                    item[1]
                    for item in msg_data
                    if isinstance(item, tuple)
                ),
                None
            )

            if raw_email is None:
                continue

            message = email.message_from_bytes(
                raw_email,
                policy=policy.default
            )

            body_part = message.get_body(
                preferencelist=("plain", "html")
            )

            body = (
                body_part.get_content()
                if body_part else ""
            )

            emails.append({
                "uid": email_id.decode(),
                "sender": str(message.get("From", "")),
                "subject": str(message.get("Subject", "")),
                "date": str(message.get("Date", "")),
                "message_id": str(message.get("Message-ID", "")),
                "body": body
            })

    return emails


@mcp.tool()
def search_emails(
    sender: str = "",
    subject: str = "",
    keyword: str = "",
    limit: int = 5
):
    """Search Gmail emails by sender, subject or keyword.
    Includes both read and unread emails.
    """

    if not 1 <= limit <= 20:
        raise ValueError("Limit must be between 1 and 20")

    def quote(value):
        if any(c in value for c in "\r\n\x00"):
            raise ValueError("Invalid search value")
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'

    criteria = []

    if sender:
        criteria.extend(["FROM", quote(sender)])

    if subject:
        criteria.extend(["SUBJECT", quote(subject)])

    if keyword:
        criteria.extend(["TEXT", quote(keyword)])

    if not criteria:
        criteria = ["ALL"]

    emails = []

    with connect_gmail() as mail:

        status, _ = mail.select("INBOX", readonly=True)

        if status != "OK":
            raise RuntimeError("Cannot open inbox")

        status, data = mail.uid(
            "search",
            None,
            *criteria
        )

        if status != "OK":
            raise RuntimeError("Email search failed")

        email_ids = data[0].split()

        for email_id in email_ids[-limit:][::-1]:

            status, msg_data = mail.uid(
                "fetch",
                email_id,
                "(BODY.PEEK[HEADER])"
            )

            if status != "OK":
                continue

            raw_email = next(
                (
                    item[1]
                    for item in msg_data
                    if isinstance(item, tuple)
                ),
                None
            )

            if raw_email is None:
                continue

            message = email.message_from_bytes(
                raw_email,
                policy=policy.default
            )

            emails.append({
                "uid": email_id.decode(),
                "sender": str(message.get("From", "")),
                "subject": str(message.get("Subject", "")),
                "date": str(message.get("Date", ""))
            })

    return emails


@mcp.tool()
def read_email(uid: str):
    """Read the complete content of a specific inbox email
    using the UID returned by search_emails.
    """

    if not uid.isascii() or not uid.isdigit():
        raise ValueError("Invalid email UID")

    with connect_gmail() as mail:

        status, _ = mail.select("INBOX", readonly=True)

        if status != "OK":
            raise RuntimeError("Cannot open inbox")

        status, msg_data = mail.uid(
            "fetch",
            uid,
            "(BODY.PEEK[])"
        )

        if status != "OK":
            raise RuntimeError("Email retrieval failed")

        raw_email = next(
            (
                item[1]
                for item in msg_data
                if isinstance(item, tuple)
            ),
            None
        )

        if raw_email is None:
            raise ValueError("Email not found")

        message = email.message_from_bytes(
            raw_email,
            policy=policy.default
        )

        body_part = message.get_body(
            preferencelist=("plain", "html")
        )

        body = (
            body_part.get_content()
            if body_part else ""
        )

        return {
            "uid": uid,
            "sender": str(message.get("From", "")),
            "reply_to": str(message.get("Reply-To", "")),
            "recipient": str(message.get("To", "")),
            "subject": str(message.get("Subject", "")),
            "date": str(message.get("Date", "")),
            "message_id": str(message.get("Message-ID", "")),
            "references": str(message.get("References", "")),
            "body": body
        }



@mcp.tool()
def prepare_reply(uid: str, body: str):
    """Prepare an email reply without sending it."""

    if not body.strip():
        raise ValueError("Reply body cannot be empty")

    original = read_email(uid)

    address_header = (
        original["reply_to"] or original["sender"]
    )

    addresses = getaddresses([address_header])

    if len(addresses) != 1:
        raise ValueError("Expected one reply recipient")

    recipient = addresses[0][1]

    if not recipient or "@" not in recipient:
        raise ValueError("Invalid recipient")

    normalized = recipient.lower().replace("-", "")

    if "noreply" in normalized:
        raise ValueError("Cannot reply to no-reply address")

    subject = original["subject"]

    if not subject.lower().startswith("re:"):
        subject = "Re: " + subject

    return {
        "uid": uid,
        "recipient": recipient,
        "subject": subject,
        "body": body,
        "message_id": original["message_id"],
        "references": original["references"]
    }


@mcp.tool()
def send_reply(
    recipient: str,
    subject: str,
    body: str,
    message_id: str,
    references: str
):
    """Send an approved email reply using SMTP."""

    if not body.strip():
        raise ValueError("Reply body cannot be empty")

    addresses = getaddresses([recipient])

    if len(addresses) != 1 or addresses[0][1] != recipient:
        raise ValueError("Invalid reply recipient")

    if "@" not in recipient:
        raise ValueError("Invalid recipient")

    if "noreply" in recipient.lower().replace("-", ""):
        raise ValueError("Cannot reply to no-reply address")

    message = EmailMessage()

    message["From"] = GMAIL_EMAIL
    message["To"] = recipient
    message["Subject"] = subject
    message["Message-ID"] = make_msgid()

    if message_id:

        message["In-Reply-To"] = message_id

        message["References"] = (
            references + " " + message_id
        ).strip()

    message.set_content(body)

    with smtplib.SMTP_SSL(
        SMTP_HOST,
        SMTP_PORT,
        context=ssl.create_default_context(),
        timeout=30
    ) as smtp:

        smtp.login(
            GMAIL_EMAIL,
            GMAIL_APP_PASSWORD
        )

        smtp.send_message(
            message,
            to_addrs=[recipient]
        )

    return {
        "status": "sent",
        "recipient": recipient,
        "subject": subject
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")