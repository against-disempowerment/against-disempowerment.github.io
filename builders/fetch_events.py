#!/usr/bin/env python3

import urllib.request
from datetime import datetime, time, timedelta
from html import escape
from zoneinfo import ZoneInfo

import icalendar
import recurring_ical_events

USER_AGENT = "AgainstDisempowermentSiteEvents/1.0"
TIMEZONE = ZoneInfo("America/Los_Angeles")
DAYS_AHEAD = 365


def to_local(value):
    if isinstance(value, datetime):
        return value.astimezone(TIMEZONE)
    return datetime.combine(value, time(), TIMEZONE)


def format_day(moment):
    return f"{moment:%A, %B %-d}"


def format_when(event):
    """Describe the time; the start date is shown in the calendar tile."""
    start, end = to_local(event.start), to_local(event.end)

    if not isinstance(event.start, datetime):
        last_day = max(start, end - timedelta(days=1))
        if last_day.date() == start.date():
            return "All day"
        return f"Through {format_day(last_day)}"

    if start == end:
        return f"{start:%-I:%M %p}"
    if start.date() != end.date():
        return f"{start:%-I:%M %p} – {format_day(end)}, {end:%-I:%M %p}"
    start_format = "%-I:%M" if f"{start:%p}" == f"{end:%p}" else "%-I:%M %p"
    return f"{start:{start_format}}–{end:%-I:%M %p}"


def fetch_events(feed_url):
    request = urllib.request.Request(feed_url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=20) as response:
        calendar = icalendar.Calendar.from_ical(response.read())

    now = datetime.now(TIMEZONE)

    # Expands repeating events into individual dates
    events = recurring_ical_events.of(calendar).between(now, now + timedelta(days=DAYS_AHEAD))
    events = [event 
              for event in events 
              if event.get("STATUS") != "CANCELLED"
              and str(event.get("SUMMARY", "")).strip()  # skip untitled events
             ]
    
    return sorted(events, key=lambda event: to_local(event.start))


def generate_events(feed_url, event_depth):
    try:
        events = fetch_events(feed_url)
    except Exception as error:
        print(f"Could not fetch {feed_url}: {error}")
        return "<p>Upcoming events are unavailable right now.</p>"
    if not events:
        return "<p>No upcoming events.</p>"

    event_blocks = []
    for event in events[:event_depth]:
        title = escape(str(event["SUMMARY"]))
        start = to_local(event.start)
        details = format_when(event)
        if event.get("LOCATION"):
            details += f"<br>{escape(str(event['LOCATION']))}"
        event_blocks.append(f"""<div class="event">
          <time class="date" datetime="{start:%Y-%m-%d}">
            <span class="month">{start:%b}</span>
            <span class="day">{start:%-d}</span>
            <span class="weekday">{start:%a}</span>
          </time>
          <div>
            <b>{title}</b><br>
            <small>{details}</small>
          </div>
        </div>""")
    return "\n".join(event_blocks)
