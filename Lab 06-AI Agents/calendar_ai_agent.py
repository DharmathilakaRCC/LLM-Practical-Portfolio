
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from langchain_ollama import ChatOllama

from calendar_agent import (
    create_calendar_event,
    get_events_for_date
)


# --------------------------------
# CONFIGURATION
# --------------------------------

TIMEZONE = ZoneInfo("Asia/Colombo")

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# --------------------------------
# CHECK CALENDAR
# --------------------------------

def check_schedule(date_text):

    today = datetime.now(TIMEZONE).date()

    if date_text == "today":

        selected_date = today

    elif date_text == "tomorrow":

        selected_date = today + timedelta(days=1)

    else:

        selected_date = datetime.strptime(
            date_text,
            "%Y-%m-%d"
        ).date()

    print("\nChecking calendar for:", selected_date)

    events = get_events_for_date(selected_date)

    if not events:

        print("\nAI: No events found for this date.")

    else:

        print("\nAI: Your scheduled events:")

        for event in events:

            title = event.get(
                "summary",
                "Untitled event"
            )

            start = event.get("start", {})

            event_time = (
                start.get("dateTime")
                or start.get("date")
            )

            print("-", title, "|", event_time)


# --------------------------------
# CREATE NEW EVENT
# --------------------------------

def schedule_event():

    print("\nCREATE A GOOGLE CALENDAR EVENT")

    title = input("Event title: ").strip()

    date_text = input(
        "Date (today/tomorrow/YYYY-MM-DD): "
    ).lower().strip()

    today = datetime.now(TIMEZONE).date()

    if date_text == "today":

        event_date = today

    elif date_text == "tomorrow":

        event_date = today + timedelta(days=1)

    else:

        event_date = datetime.strptime(
            date_text,
            "%Y-%m-%d"
        ).date()

    start = input(
        "Start time (e.g. 10:00 AM): "
    )

    end = input(
        "End time (e.g. 11:00 AM): "
    )

    description = input(
        "Description: "
    )

    start_time = datetime.strptime(
        start,
        "%I:%M %p"
    ).strftime("%H:%M")

    end_time = datetime.strptime(
        end,
        "%I:%M %p"
    ).strftime("%H:%M")

    start_datetime = datetime.combine(
        event_date,
        datetime.strptime(start_time, "%H:%M").time(),
        tzinfo=TIMEZONE
    )

    end_datetime = datetime.combine(
        event_date,
        datetime.strptime(end_time, "%H:%M").time(),
        tzinfo=TIMEZONE
    )

    if start_datetime < datetime.now(TIMEZONE):

        print("\nAI: Cannot create an event in the past.")
        return

    if end_datetime <= start_datetime:

        print("\nAI: End time must be after start time.")
        return

    print("\nEVENT DETAILS")

    print("Title:", title)
    print("Date:", event_date)
    print("Time:", start, "-", end)
    print("Description:", description)

    confirm = input(
        "\nCreate this event? (yes/no): "
    ).lower().strip()

    if confirm == "yes":

        create_calendar_event(
            title,
            event_date.strftime("%Y-%m-%d"),
            start_time,
            end_time,
            description
        )

    else:

        print("\nAI: Event creation cancelled.")


# --------------------------------
# MAIN AI AGENT
# --------------------------------

def main():

    print("\n================================")
    print("GOOGLE CALENDAR AI AGENT")
    print("================================")

    print("Model: llama3.2:3b")
    print("Timezone: Asia/Colombo")

    print("\nCommands:")
    print("1. Check today's schedule")
    print("2. Check tomorrow's schedule")
    print("3. Schedule an event")
    print("4. Exit")

    while True:

        user_input = input("\nYou: ").lower().strip()

        if user_input in ["exit", "quit", "bye"]:

            print("\nAI: Goodbye!")
            break

        # Check today's events

        elif (
            "today" in user_input
            and any(word in user_input for word in [
                "event", "schedule", "calendar", "meeting"
            ])
        ):

            check_schedule("today")

        # Check tomorrow's events

        elif (
            "tomorrow" in user_input
            and any(word in user_input for word in [
                "event", "schedule", "calendar", "meeting"
            ])
        ):

            check_schedule("tomorrow")

        # Create an event

        elif (
            "schedule a meeting" in user_input
            or "schedule an event" in user_input
            or "create event" in user_input
            or "add event" in user_input
        ):

            schedule_event()

        # General AI conversation

        else:

            response = llm.invoke(user_input)

            print("\nAI:", response.content)


# --------------------------------
# RUN PROGRAM
# --------------------------------

if __name__ == "__main__":

    main()
