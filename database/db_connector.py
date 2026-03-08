from cs50 import SQL

db = SQL("sqlite:///database/database.db")

# Fetching rules from database and formating in into dictionary with standing as key
def get_rules():
    response = db.execute("SELECT * FROM points")
    data = {}
    for rule in response:
        data[rule['standing']] = {
            'driver_points': rule['driver_points'],
            'driver_multiplier': rule['driver_multiplier'],
            'team_points': rule['team_points'],
            'team_multiplier': rule['team_multiplier']
        }
    return data

# Fetching bonus from database and returning only its value
def get_bonus():
    response = db.execute("SELECT * FROM bonus")
    return response[0]['bonus']

# Fetching players from database and formating in into dictionary with player name as key
def get_players():
    response = db.execute("SELECT * FROM players")
    data = {}
    for player in response:
        data[player['name'].lower()] = player['id']
    return data

# Fetching player tips from database (based on their id) and formating the result into dictionary with standing as key
def get_player_tips(player_id):
    response = db.execute("""
        SELECT  tips.standing_tip AS 'Standing', 
                drivers.name AS 'Driver', points.driver_multiplier AS 'D_X', 
                teams.name AS 'Team', points.team_multiplier AS 'T_X'
        FROM tips
        JOIN drivers ON drivers.id = tips.driver_tip
        LEFT JOIN teams ON teams.id = tips.team_tip
        JOIN points ON points.standing = tips.standing_tip
        WHERE player_id = ?
        ORDER BY Standing;
    """, player_id)
    data = {}
    for tip in response:
        data[tip['Standing']] = {
            'Driver': tip['Driver'],
            'D_X': tip['D_X'],
            'Team': tip['Team'],
            'T_X': tip['T_X']
        }
    return data