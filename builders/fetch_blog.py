#!/usr/bin/env python3

import json
import urllib.request
from datetime import datetime
from html import escape
from urllib.parse import quote

RSS2JSON_URL = "https://api.rss2json.com/v1/api.json?rss_url="
USER_AGENT = "AgainstDisempowermentSiteBlogRoll/1.0"


def fetch_posts(feed_url):
    request = urllib.request.Request(
        RSS2JSON_URL + quote(feed_url, safe=""),
        headers={"User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        data = json.load(response)
    if data.get("status") != "ok":
        raise ValueError(f"rss2json error: {data.get('message')}")
    return [
        (
            item["title"],
            item["link"],
            datetime.strptime(item["pubDate"], "%Y-%m-%d %H:%M:%S"),
        )
        for item in data["items"]
    ]


def generate_posts(feed_url, blog_depth):
    try:
        posts = fetch_posts(feed_url)
    except Exception as error:
        print(f"Could not fetch {feed_url}: {error}")
        return "<p>Recent posts are unavailable right now.</p>"
    if not posts:
        return "<p>No posts yet.</p>"


    post_blocks = []
    for title, link, date in posts[:blog_depth]:
        post_blocks.append(f"""<p><a href="{escape(link)}"><b>{escape(title)}</b></a><br>
        <small>{date:%B %-d, %Y}</small></p>""")
    return "\n".join(post_blocks)
