
import os
import pickle

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# Google Calendar permissions
SCOPES = [
    "https://www.googleapis.com/auth/calendar"
]

TIMEZONE = ZoneInfo("Asia/Colombo")


# --------------------------------
# GOOGLE CALENDAR AUTHENTICATION
# --------------------------------

def authenticate_google_calendar():

    credentials = None

    if os.path.exists("token.pickle"):

        with open("token.pickle", "rb") as token:
            credentials = pickle.load(token)

    if not credentials or not credentials.valid:

        if credentials and credentials.expired and credentials.refresh_token:

            credentials.refresh(Request())

        else:

            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )

            credentials = flow.run_local_server(port=0)

        with open("token.pickle", "wb") as token:
            pickle.dump(credentials, token)

    service = build(
        "calendar",
        "v3",
        credentials=credentials
    )

    return service


# --------------------------------
# GET EVENTS FOR ANY DATE
# --------------------------------

def get_events_for_date(selected_date):

    service = authenticate_google_calendar()

    start_of_day = datetime.combine(
        selected_date,
        datetime.min.time(),
        tzinfo=TIMEZONE
    )

    end_of_day = start_of_day + timedelta(days=1)

    events_result = service.events().list(
        calendarId="primary",
        timeMin=start_of_day.isoformat(),
        timeMax=end_of_day.isoformat(),
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    events = events_result.get("items", [])

    if not events:
        print("No events found for this date.")

    else:

        for event in events:

            print(
                "Event:",
                event.get("summary", "Untitled event")
            )

            start = event.get("start", {})

            print(
                "Start:",
                start.get("dateTime", start.get("date"))
            )

    return events


# --------------------------------
# GET TODAY'S EVENTS
# --------------------------------

def get_today_events():

    today = datetime.now(TIMEZONE).date()

    return get_events_for_date(today)


# --------------------------------
# CREATE GOOGLE CALENDAR EVENT
# --------------------------------

def create_calendar_event(
    title,
    date,
    start_time,
    end_time,
    description=""
):

    service = authenticate_google_calendar()

    start_datetime = datetime.strptime(
        f"{date} {start_time}",
        "%Y-%m-%d %H:%M"
    ).replace(tzinfo=TIMEZONE)

    end_datetime = datetime.strptime(
        f"{date} {end_time}",
        "%Y-%m-%d %H:%M"
    ).replace(tzinfo=TIMEZONE)

    event = {
        "summary": title,
        "description": description,

        "start": {
            "dateTime": start_datetime.isoformat(),
            "timeZone": "Asia/Colombo"
        },

        "end": {
            "dateTime": end_datetime.isoformat(),
            "timeZone": "Asia/Colombo"
        }
    }

    created_event = service.events().insert(
        calendarId="primary",
        body=event
    ).execute()

    print("\nEvent created successfully!")

    print("Event:", created_event.get("summary"))

    print("Link:", created_event.get("htmlLink"))

    return created_event
