# against-disempowerment.github.io
Against Disempowerment Website

## Build

From the repo root, run `pip install -r requirements.txt` once, then
`python3 builders/build.py` (Python 3.11+). It fills in
`builders/template.html` with member cards from `members/`, upcoming
events from the public Google Calendar, and the latest posts from the Substack, and writes `index.html`.

Since `index.html` is generated, all edits should be made on `builders/template.html`. 
GitHub Actions rebuilds the site hourly and after pushes to `main`.
