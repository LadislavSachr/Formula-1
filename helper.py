from database.db_connector import get_player_tips

# Returns tips and their calculated values based on driver/team standings
def tips_helper(player_id, rules, teams_standings, drivers_standings):
    # Fetch tips of a player
    tips = get_player_tips(player_id)

    # 2 for loops assigning a value to driver/team based on their standings and our rule set
    for team in teams_standings:
        try:
            points = rules[teams_standings[team]['position']]['team_points']
        except KeyError:
            points = None
        teams_standings[team]['value'] = points

    for driver in drivers_standings:
        try:
            points =  rules[drivers_standings[driver]['position']]['driver_points']
        except KeyError:
            points = None
        drivers_standings[driver]['value'] = points

    total = 0

    # Loop in which we calculate points of each tip in standings ( driver/team value * tip multiplier based on our rules )
    # We also calculate total points in each step and check if we got bonus ( tip == driver/team position in standings )
    for tip in tips:
        try:
            if drivers_standings[tips[tip]['Driver']]['value'] != None:
                tips[tip]['D_P'] = drivers_standings[tips[tip]['Driver']]['value'] * tips[tip]['D_X']
            else:
                tips[tip]['D_P'] = 0

            if tip == drivers_standings[tips[tip]['Driver']]['position']:
                tips[tip]['D_B'] = 25
            else:
                tips[tip]['D_B'] = 0
        except KeyError:
            tips[tip]['D_P'] = 0
            tips[tip]['D_B'] = 0

        total += tips[tip]['D_P'] + tips[tip]['D_B']

        # Because we have only 5 teams we are skipping after 5th standing (including)
        if tips[tip]['Team'] == None:
            continue
        try:
            if teams_standings[tips[tip]['Team']]['value'] != None:
                tips[tip]['T_P'] = teams_standings[tips[tip]['Team']]['value'] * tips[tip]['T_X']
            else:
                tips[tip]['T_P'] = 0
            if tip == teams_standings[tips[tip]['Team']]['position']:
                tips[tip]['T_B'] = 25
            else:
                tips[tip]['T_B'] = 0
        except KeyError:
            tips[tip]['T_P'] = 0
            tips[tip]['T_B'] = 0

        total += tips[tip]['T_P'] + tips[tip]['T_B']

    data = {
        'tips': tips,
        'total': total
    }
    
    return data
