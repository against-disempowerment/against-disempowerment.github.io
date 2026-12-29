from hashlib import sha256
from pathlib import Path

from build_members import generate_member_cards
from fetch_blog import generate_posts
from fetch_events import generate_events

SURVEY_URL = "https://docs.google.com/forms/d/e/1FAIpQLScYEzWYeCqMnkFBNuHOpjK7rogCQbPO28BId0SM1NS0_qbBkA/viewform?usp=header"
CALENDAR_URL = "https://calendar.google.com/calendar/embed?src=against.disempowerment%40gmail.com"
CALENDAR_FEED = "https://calendar.google.com/calendar/ical/against.disempowerment%40gmail.com/public/basic.ics"
EVENT_DEPTH = 5
BLOG_URL = "https://merrickhua.substack.com" # TEMP
BLOG_DEPTH = 5

page = Path("builders/template.html").read_text(encoding="utf-8")
slots = {
    "STYLE_VERSION": sha256(Path("style.css").read_bytes()).hexdigest()[:8],
    "SURVEY_URL": SURVEY_URL,
    "CALENDAR_URL": CALENDAR_URL,
    "BLOG_URL": BLOG_URL,
    "<!-- MEMBER SLOT -->": generate_member_cards(),
    "<!-- EVENT SLOT -->": generate_events(CALENDAR_FEED, EVENT_DEPTH),
    "<!-- BLOG SLOT -->": generate_posts(f"{BLOG_URL}/feed", BLOG_DEPTH),
}

for slot, content in slots.items():
    if slot not in page:
        raise SystemExit(f"{slot} not found in template.html")
    page = page.replace(slot, content)

Path("index.html").write_text(page, encoding="utf-8")
