#!/usr/bin/env python3

import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from html import escape
from pathlib import Path

def generate_posts(feed_url, blog_depth):
    request = urllib.request.Request(feed_url, 
                                     headers={"User-Agent": "AgainstDisempowermentSiteBlogRoll/1.0"})
    with urllib.request.urlopen(request, timeout=20) as response:
        items = ET.parse(response).findall("channel/item")[:blog_depth]
    if not items:
        return "<p>No posts yet.</p>"

    posts = []
    for item in items:
        title = escape(item.findtext("title"))
        link = escape(item.findtext("link"))
        date = datetime.strptime(item.findtext("pubDate"), "%a, %d %b %Y %H:%M:%S %Z")
        posts.append(
            f'<p><a href="{link}"><b>{title}</b></a><br>\n'
            f'   <small>{date:%B %-d, %Y}</small></p>'
        )

    return "\n".join(posts)
