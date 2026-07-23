from datetime import datetime, timedelta
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


SCOPES = ["https://www.googleapis.com/auth/calendar"]

BASE_DIR = Path(__file__).parent
TOKEN_FILE = BASE_DIR / "calendar_token.json"


def _to_datetime(value):
    """Coerce a str or datetime into a datetime. Returns None if value is None."""
    if value is None:
        return None
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        return datetime.fromisoformat(value)
    raise TypeError(f"Cannot convert {type(value)} to datetime")


def schedule_event(
    event_name: str,
    start_time,
    location: str = "",
    end_time=None,
):
    start_time = _to_datetime(start_time)
    end_time = _to_datetime(end_time)

    if end_time is None:
        end_time = start_time + timedelta(minutes=15)

    creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    service = build("calendar", "v3", credentials=creds)

    event = {
        "summary": event_name,
        "location": location,
        "start": {
            "dateTime": start_time.isoformat(),
            "timeZone": "Asia/Kolkata",
        },
        "end": {
            "dateTime": end_time.isoformat(),
            "timeZone": "Asia/Kolkata",
        },
    }

    return service.events().insert(
        calendarId="primary",
        body=event,
    ).execute()