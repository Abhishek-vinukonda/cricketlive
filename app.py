import os
from flask import Flask, render_template, request, redirect, jsonify
import sqlite3
import requests
import time

app = Flask(__name__)

API_KEY = "fcd5f6b5-c22d-45cd-9883-094fb27557c0"

# ── Cache storage ──
cache = {
    "matches": None,
    "matches_time": 0,
    "series": None,
    "series_time": 0
}

CACHE_TIME = 900  # 15 minutes in seconds

def get_matches():
    current_time = time.time()
    if cache["matches"] is None or current_time - cache["matches_time"] > CACHE_TIME:
        url = f"https://api.cricapi.com/v1/currentMatches?apikey={API_KEY}&offset=0"
        response = requests.get(url)
        data = response.json()
        if data.get("status") == "success":
            cache["matches"] = data["data"]
            cache["matches_time"] = current_time
            print("✅ Matches fetched from API")
        else:
            print("❌ API error:", data)
    else:
        print("📦 Matches loaded from cache")
    return cache["matches"] or []

def get_series():
    current_time = time.time()
    if cache["series"] is None or current_time - cache["series_time"] > CACHE_TIME:
        url = f"https://api.cricapi.com/v1/series?apikey={API_KEY}&offset=0"
        response = requests.get(url)
        data = response.json()
        if data.get("status") == "success":
            cache["series"] = data["data"]
            cache["series_time"] = current_time
            print("✅ Series fetched from API")
        else:
            print("❌ API error:", data)
    else:
        print("📦 Series loaded from cache")
    return cache["series"] or []


# ── Routes ──

@app.route("/")
def index():
    matches = get_matches()

    grouped = {}
    for match in matches:
        name = match.get("name", "")
        parts = name.split(",")
        series = parts[-1].strip() if len(parts) >= 2 else "Other Matches"
        if series not in grouped:
            grouped[series] = []
        grouped[series].append(match)

    return render_template("index.html", grouped=grouped)


@app.route("/match/<match_id>")
def match_detail(match_id):
    # Check cache first
    matches = get_matches()
    match = next((m for m in matches if m["id"] == match_id), None)

    if not match:
        # Fetch individually if not in cache
        url = f"https://api.cricapi.com/v1/match_info?apikey={API_KEY}&id={match_id}"
        response = requests.get(url)
        data = response.json()
        if data.get("status") != "success":
            return render_template("match.html", match=None, error="Match not found.")
        match = data["data"]

    return render_template("match.html", match=match)


@app.route("/standings")
def standings():
    series_list = get_series()
    return render_template("standings.html", series_list=series_list)


@app.route("/players")
def players():
    return render_template("players.html")


@app.route("/player/search")
def player_search():
    name = request.args.get("name", "")
    if not name:
        return render_template("players.html", error="Please enter a player name")

    search_url = f"https://api.cricapi.com/v1/players?apikey={API_KEY}&offset=0&search={name}"
    search_res = requests.get(search_url).json()

    if search_res.get("status") != "success":
        return render_template("players.html", error="API error. Try again.")

    players_list = search_res.get("data", [])
    if len(players_list) == 0:
        return render_template("players.html", error="No player found. Try another name.")

    player_id = players_list[0]["id"]

    info_url = f"https://api.cricapi.com/v1/players_info?apikey={API_KEY}&id={player_id}"
    info_res = requests.get(info_url).json()

    if info_res.get("status") != "success":
        return render_template("players.html", error="Could not load player details.")

    player = info_res.get("data", {})
    return render_template("players.html", player=player)


@app.route("/ticker")
def ticker():
    matches = get_matches()  # uses cache, no extra API hit
    return jsonify(matches)


@app.route("/add", methods=["GET", "POST"])
def add_match():
    if request.method == "POST":
        team1 = request.form["team1"]
        team2 = request.form["team2"]
        score = request.form["score"]
        status = request.form["status"]
        conn = sqlite3.connect("cricket.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO matches (team1, team2, score, status) VALUES (?, ?, ?, ?)",
                       (team1, team2, score, status))
        conn.commit()
        conn.close()
        return redirect("/")
    return render_template("add_match.html")


@app.route("/delete/<int:match_id>")
def delete_match(match_id):
    conn = sqlite3.connect("cricket.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM matches WHERE id = ?", (match_id,))
    conn.commit()
    conn.close()
    return redirect("/")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")
from flask import Response

@app.route("/sitemap.xml")
def sitemap():
    with open("sitemap.xml", "r") as f:
        content = f.read()
    return Response(content, mimetype="application/xml")
@app.route('/sitemap.xml')
def sitemap():
    return Response(
        render_template('sitemap.xml'),
        mimetype='application/xml'
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))