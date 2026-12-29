from html import escape
from pathlib import Path
import tomllib

def member_card(path):
    with open(path, "rb") as f:
        member = {k: escape(v) 
                  for k, v in tomllib.load(f).items()
                 }
    # TODO: make flexible
    card = f"""<figure>
          <img src="members/{path.parent.name}/photo.jpg" alt="Photo of {member['name']}">
          <figcaption>
            <b>{member['name']}</b><br>
            <small>{member['title']}</small><br>
            <small><i>{member['quote']}</i></small>
          </figcaption>
        </figure>"""
    return card

def generate_member_cards():
    member_list = [member_card(p) 
                   for p in sorted(Path("members").glob("*/info.toml"))]
    return "\n".join(member_list)
