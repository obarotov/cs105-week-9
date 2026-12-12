from flask import Flask, render_template

from content import PROFILE, PROJECTS, SOCIAL_LINKS

app = Flask(__name__)


@app.context_processor
def inject_globals():
    return {
        "profile": PROFILE,
        "social_links": SOCIAL_LINKS,
    }


@app.route("/")
def index():
    return render_template("index.html", projects=PROJECTS[:3], has_more=len(PROJECTS) > 3)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/projects")
def projects():
    return render_template("projects.html", projects=PROJECTS)


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
