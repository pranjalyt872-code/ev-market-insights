"""Flask site that embeds the Tableau Public dashboard and story."""
import os
from flask import Flask, render_template

app = Flask(__name__)

# Paste your Tableau Public share links here.
DASHBOARD_URL = os.getenv("DASHBOARD_URL", "https://public.tableau.com/views/EVMarketInsights_17987091311630/EVDashboard?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link")
STORY_URL = os.getenv("STORY_URL", "https://public.tableau.com/views/EVMarketInsights_17987091311630/EVStory?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link")


def embed(url):
    if not url:
        return ""
    return url.split("?")[0] + "?:showVizHome=no&:embed=true"


@app.route("/")
def home():
    return render_template("index.html", title="Overview", url=None)


@app.route("/dashboard")
def dashboard():
    return render_template("index.html", title="Dashboard", url=embed(DASHBOARD_URL))


@app.route("/story")
def story():
    return render_template("index.html", title="Story", url=embed(STORY_URL))


if __name__ == "__main__":
    app.run()
