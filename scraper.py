import requests
from bs4 import BeautifulSoup

# URL's where we are fetching our data from
DRIVERS_URL = "https://www.formula1.com/en/results/2026/drivers"
TEAMS_URL = "https://www.formula1.com/en/results/2026/team"
        
# Function that gets driver standings data from Formula 1 official website
def fetch_drivers_standings():
    data = {}
    drivers_response = requests.get(DRIVERS_URL)
    drivers_soup = BeautifulSoup(drivers_response.text, "html.parser")
    standings = drivers_soup.find_all("tr")
    for position in standings:
        driver_data = position.find_all("td")
        if driver_data:
            position = int(driver_data[0].get_text(strip=True))
            driver = driver_data[1].get_text(" ", strip=True)[:-4]
            points = int(driver_data[4].get_text(strip=True))
            data[driver] = {"position": position, "points": points}
    return data

# Function that gets team standings data from Formula 1 official website
def fetch_teams_standings():
    data = {}
    teams_response = requests.get(TEAMS_URL)
    teams_soup = BeautifulSoup(teams_response.text, "html.parser")
    standings = teams_soup.find_all("tr")
    for position in standings:
        team_data = position.find_all("td")
        if team_data:
            position = int(team_data[0].get_text(strip=True))
            team = team_data[1].get_text(" ", strip=True)
            points = int(team_data[2].get_text(strip=True))
            data[team] = {"position": position, "points": points}
    return data