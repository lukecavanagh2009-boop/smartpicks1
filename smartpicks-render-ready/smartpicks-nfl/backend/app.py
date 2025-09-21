
from flask import Flask, jsonify
import requests
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

API_KEY = os.getenv("ODDS_API_KEY")
SPORT = "americanfootball_nfl"
REGION = "us"
MARKETS = "h2h,spreads,totals"

@app.route("/api/games")
def get_games():
    url = f"https://api.the-odds-api.com/v4/sports/{SPORT}/odds?regions={REGION}&markets={MARKETS}&apiKey={API_KEY}"
    res = requests.get(url)
    if res.status_code != 200:
        return jsonify({"error": "Failed to fetch odds"}), 500
    return jsonify(res.json())

@app.route("/api/parlays")
def get_parlays():
    parlays = [
        {
            "type": "Low Risk",
            "bets": [
                {"team": "Chiefs", "bet": "Moneyline"},
                {"team": "49ers", "bet": "Moneyline"}
            ],
            "odds": "+125"
        },
        {
            "type": "High Risk",
            "bets": [
                {"team": "Cowboys", "bet": "Spread -6.5"},
                {"team": "Dolphins", "bet": "Over 52.5"},
                {"team": "Ravens", "bet": "Moneyline"}
            ],
            "odds": "+725"
        }
    ]
    return jsonify(parlays)

if __name__ == "__main__":
    app.run(debug=True)
