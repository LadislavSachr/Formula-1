from flask import Flask, render_template
from database.db_connector import get_rules, get_bonus, get_players
from scraper import fetch_drivers_standings, fetch_teams_standings
from helper import tips_helper

app = Flask(__name__)

# Homepage
@app.route("/")
def home():
    return render_template("home.html")

# Standings
@app.route("/standings/<decider>")
def standings(decider):
    if decider.lower() not in ["driver", "team"]:
        return render_template("error.html")
    
    rules = get_rules()
    if decider.lower() == "driver":
        standings = fetch_drivers_standings()
    else:
        standings = fetch_teams_standings()

    for position in standings:
        try:
            points = rules[standings[position]['position']][f'{decider.lower()}_points']
        except KeyError:
            points = None
        standings[position]['value'] = points
        
    return render_template("standings.html", standings=standings, decider=decider)

# Tips
@app.route("/tips/<name>")
def tips(name):
    name = name.lower()
    players = get_players()
    if name not in players:
        return render_template("error.html")
    
    rules = get_rules()
    teams_standings = fetch_teams_standings()
    drivers_standings = fetch_drivers_standings()
    data = tips_helper(players[name], rules, teams_standings, drivers_standings)
    return render_template("/tips.html", tips=data['tips'], name=name.upper(), total=data['total'])

# Results
@app.route("/result")
def result():
    players = get_players()
    rules = get_rules()
    teams_standings = fetch_teams_standings()
    drivers_standings = fetch_drivers_standings()
    data = {}

    # Loop through players and call our helper function to calculate totals
    for name in players:
        data[tips_helper(players[name], rules, teams_standings, drivers_standings)['total']] = name

    # Sort from highest to lowest based on total points   
    sorted_list = sorted(data.items(), key=lambda item: item[0], reverse=True)
    return render_template("result.html", standings=sorted_list)

# Rules
@app.route("/rules")
def rules():
    rules = get_rules()
    bonus = get_bonus()
    return render_template("rules.html", rules=rules, bonus=bonus)

if __name__ == "__main__":
    app.run(debug=True)