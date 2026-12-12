# Otabek Barotov

Personal website built with Flask for CS105 at Dushanbe Innovation Institute.

## Running locally

Requires Python 3.13 and [uv](https://docs.astral.sh/uv/).

```sh
uv sync
uv run flask run --debug
```

Then open http://127.0.0.1:5000.

Without uv:

```sh
python -m venv .venv
source .venv/bin/activate
pip install flask
flask run --debug
```

## Project layout

```
app.py          routes
content.py      profile, social links and projects
templates/      Jinja templates (layout.html is the base, icons/ holds SVG icons)
static/         style.css, script.js, favicon
```

All site content lives in `content.py`. To add a project, append an entry to
`PROJECTS`. To add a social link, add an entry to `SOCIAL_LINKS` and put its
SVG icon in `templates/icons/`.

Colors are defined as CSS variables at the top of `static/style.css`.

## Credits

Icons are from [Bootstrap Icons](https://icons.getbootstrap.com/) (MIT License).
