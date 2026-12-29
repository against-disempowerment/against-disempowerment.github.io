# against-disempowerment.github.io
Against Disempowerment Website

## Build

From the repo root, run `python3 builders/build.py` (Python 3.11+). It fills in
`builders/template.html` with member cards from `members/` and the latest
posts from the Against Disempowerment Substack, and writes `index.html`.

Since `index.html` is generated, all edits should be made on `builders/template.html`. 
GitHub Actions rebuilds the site hourly and after pushes to `main`.
