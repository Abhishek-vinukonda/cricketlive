import os
import time
import sqlite3
import requests
from datetime import date
from flask import Flask, render_template, request, redirect, jsonify, Response

app = Flask(__name__)

# ── API Keys ──
API_KEY = "fcd5f6b5-c22d-45cd-9883-094fb27557c0"
HIGHLIGHTLY_KEY = "1f702590-f1a4-446a-bd84-5bfdeb5e1c76"
HIGHLIGHTLY_HOST = "cricket.highlightly.net"
HIGHLIGHTLY_URL = "https://cricket.highlightly.net"

# ── Cache ──
CACHE_TIME = 900  # 15 minutes

cache = {
    "matches": None,
    "matches_time": 0,
    "series": None,
    "series_time": 0
}

highlightly_cache = {
    "matches": None,
    "matches_time": 0
}

# ── CricAPI functions ──
def get_matches():
    current_time = time.time()
    if cache["matches"] is None or current_time - cache["matches_time"] > CACHE_TIME:
        url = f"https://api.cricapi.com/v1/currentMatches?apikey={API_KEY}&offset=0"
        response = requests.get(url)
        data = response.json()
        if data.get("status") == "success":
            cache["matches"] = data["data"]
            cache["matches_time"] = current_time
            print("✅ CricAPI matches fetched")
        else:
            print("❌ CricAPI error:", data)
    else:
        print("📦 CricAPI from cache")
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
            print("✅ Series fetched")
        else:
            print("❌ Series error:", data)
    else:
        print("📦 Series from cache")
    return cache["series"] or []

# ── Highlightly functions ──
def get_highlightly_matches():
    current_time = time.time()
    if highlightly_cache["matches"] is None or current_time - highlightly_cache["matches_time"] > CACHE_TIME:
        headers = {
            "x-rapidapi-key": HIGHLIGHTLY_KEY,
            "x-rapidapi-host": HIGHLIGHTLY_HOST
        }
        params = {"date": str(date.today())}
        response = requests.get(
            f"{HIGHLIGHTLY_URL}/matches",
            headers=headers,
            params=params
        )
        data = response.json()
        if "data" in data:
            highlightly_cache["matches"] = data["data"]
            highlightly_cache["matches_time"] = current_time
            print("✅ Highlightly matches fetched")
        else:
            print("❌ Highlightly error:", data)
    else:
        print("📦 Highlightly from cache")
    return highlightly_cache["matches"] or []

def get_match_detail(match_id):
    headers = {
        "x-rapidapi-key": HIGHLIGHTLY_KEY,
        "x-rapidapi-host": HIGHLIGHTLY_HOST
    }
    response = requests.get(
        f"{HIGHLIGHTLY_URL}/matches/{match_id}",
        headers=headers
    )
    data = response.json()

    if isinstance(data, list) and len(data) > 0:
        match = data[0]
        # Print all available keys
        print("✅ Match keys:", list(match.keys()))
        print("Has squad:", "squad" in match)
        print("Has statistics:", "statistics" in match)
        print("Has inplayData:", "inplayData" in match)
        print("Has bestBatsmen:", "bestBatsmen" in match)
        return match
    return None

# ── Routes ──

@app.route("/")
def index():
    matches = get_highlightly_matches()

    live = {}
    upcoming = {}
    completed = {}

    for match in matches:
        status = match.get("state", {}).get("description", "")
        league = match.get("league", {}).get("name", "Other")

        if status in ["In play", "Tea", "Drinks", "Lunch", "Stumps", "Innings break", "Timeout"]:
            if league not in live:
                live[league] = []
            live[league].append(match)

        elif status in ["Scheduled", "Match delayed"]:
            if league not in upcoming:
                upcoming[league] = []
            upcoming[league].append(match)

        elif status == "Finished":
            if league not in completed:
                completed[league] = []
            completed[league].append(match)

    return render_template("index.html",
                         live=live,
                         upcoming=upcoming,
                         completed=completed)


@app.route("/league/<path:league_name>")
def league_matches(league_name):
    matches = get_highlightly_matches()
    league_list = [m for m in matches if m.get("league", {}).get("name", "") == league_name]
    return render_template("league.html", league_name=league_name, matches=league_list)


@app.route("/match/<match_id>")
def match_detail(match_id):
    match = get_match_detail(match_id)
    if match:
        return render_template("match.html", match=match)
    return render_template("match.html", match=None, error="Match not found.")


@app.route("/standings")
def standings():
    series_list = get_series()
    if not series_list:
        return render_template("standings.html", series_list=[],
                             error="API limit reached. Try again later.")
    return render_template("standings.html", series_list=series_list)


@app.route("/players")
def players():
    return render_template("players.html")


@app.route("/player/search")
def player_search():
    name = request.args.get("name", "")
    if not name:
        return render_template("players.html", error="Please enter a player name")

    headers = {
        "x-rapidapi-key": HIGHLIGHTLY_KEY,
        "x-rapidapi-host": HIGHLIGHTLY_HOST
    }
    params = {"name": name, "limit": 10}
    search_res = requests.get(
        f"{HIGHLIGHTLY_URL}/players",
        headers=headers,
        params=params
    ).json()

    players_list = search_res.get("data", [])
    if len(players_list) == 0:
        return render_template("players.html", error="No player found. Try another name.")

    player_id = players_list[0]["id"]
    info_res = requests.get(
        f"{HIGHLIGHTLY_URL}/players/{player_id}",
        headers=headers
    ).json()

    if isinstance(info_res, list) and len(info_res) > 0:
        player = info_res[0]
    elif isinstance(info_res, dict):
        player = info_res
    else:
        return render_template("players.html", error="Could not load player details.")

    return render_template("players.html", player=player)


@app.route("/ticker")
def ticker():
    matches = get_highlightly_matches()
    return jsonify(matches)


@app.route("/debug-match/<match_id>")
def debug_match(match_id):
    headers = {
        "x-rapidapi-key": HIGHLIGHTLY_KEY,
        "x-rapidapi-host": HIGHLIGHTLY_HOST
    }
    response = requests.get(
        f"{HIGHLIGHTLY_URL}/matches/{match_id}",
        headers=headers
    )
    return response.text


@app.route("/test-highlightly")
def test_highlightly():
    matches = get_highlightly_matches()
    return jsonify(matches[:3])


@app.route("/add", methods=["GET", "POST"])
def add_match():
    if request.method == "POST":
        team1 = request.form["team1"]
        team2 = request.form["team2"]
        score = request.form["score"]
        status = request.form["status"]
        conn = sqlite3.connect("cricket.db")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO matches (team1, team2, score, status) VALUES (?, ?, ?, ?)",
            (team1, team2, score, status)
        )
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


@app.route("/sitemap.xml")
def sitemap():
    try:
        with open("sitemap.xml", "r") as f:
            content = f.read()
        return Response(content, mimetype="application/xml")
    except:
        return Response("", mimetype="application/xml")
    
@app.route("/debug-player/<name>")
def debug_player(name):
    headers = {
        "x-rapidapi-key": HIGHLIGHTLY_KEY,
        "x-rapidapi-host": HIGHLIGHTLY_HOST
    }
    params = {"name": name, "limit": 5}
    res = requests.get(f"{HIGHLIGHTLY_URL}/players", headers=headers, params=params)
    return res.text

@app.route("/debug-inplay/<match_id>")
def debug_inplay(match_id):
    headers = {
        "x-rapidapi-key": HIGHLIGHTLY_KEY,
        "x-rapidapi-host": HIGHLIGHTLY_HOST
    }
    res = requests.get(f"{HIGHLIGHTLY_URL}/matches/{match_id}", headers=headers)
    data = res.json()
    if isinstance(data, list) and len(data) > 0:
        match = data[0]
        return jsonify({
            "inplayData": match.get("inplayData", {}),
            "statistics": match.get("statistics", [{}])[0] if match.get("statistics") else {},
            "squad": match.get("squad", [{}])[0] if match.get("squad") else {}
        })
    return jsonify({})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))