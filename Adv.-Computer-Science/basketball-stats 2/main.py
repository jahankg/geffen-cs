import csv

TEAM_ABBR = {
    "ATL": "Atlanta Hawks",
    "BOS": "Boston Celtics",
    "BKN": "Brooklyn Nets",
    "CHA": "Charlotte Hornets",
    "CHO": "Charlotte Hornets",
    "CHI": "Chicago Bulls",
    "CLE": "Cleveland Cavaliers",
    "DAL": "Dallas Mavericks",
    "DEN": "Denver Nuggets",
    "DET": "Detroit Pistons",
    "GSW": "Golden State Warriors",
    "HOU": "Houston Rockets",
    "IND": "Indiana Pacers",
    "LAC": "Los Angeles Clippers",
    "LAL": "Los Angeles Lakers",
    "MEM": "Memphis Grizzlies",
    "MIA": "Miami Heat",
    "MIL": "Milwaukee Bucks",
    "MIN": "Minnesota Timberwolves",
    "NOP": "New Orleans Pelicans",
    "NYK": "New York Knicks",
    "OKC": "Oklahoma City Thunder",
    "ORL": "Orlando Magic",
    "PHI": "Philadelphia 76ers",
    "PHO": "Phoenix Suns",
    "POR": "Portland Trail Blazers",
    "SAC": "Sacramento Kings",
    "SAS": "San Antonio Spurs",
    "TOR": "Toronto Raptors",
    "UTA": "Utah Jazz",
    "WAS": "Washington Wizards",
}

team_split = {}
teams = {}
games = []

def ensure_team(t):
    if t not in team_split:
        team_split[t] = {"home":[0.0, 0], "away":[0.0, 0]}

def corr(x, y):
    num = 0
    dx = 0
    dy = 0
    for i in range(len(x)):
        a = x[i] - sum(x) / len(x)
        b = y[i] - sum(y) / len(y)
        num += a * b
        dx += a * a
        dy += b * b
    return 0 if dx == 0 or dy == 0 else num / (dx * dy) ** 0.5

with open("averages.csv") as f:
    for row in csv.reader(f):
        if not row:
            continue
        if len(row) < 2:
            continue

        first = row[0].strip()

        if first.startswith("--- When using SR data"):
            continue

        if first.startswith("Provided by"):
            continue

        if first == "Rk":
            continue

        team_name = row[1].replace("*", "").strip()
        if team_name.lower() == "league average":
            continue

        try:
            pts = float(row[-1])
        except (ValueError, IndexError):
            continue

        teams[team_name] = pts

with open("gamedata.csv") as f:

    for row in csv.reader(f):
        if not row:
            continue

        if len(row) < 9:
            continue

        loc_str  = row[3].strip() 
        opp_abbr = row[4].strip()
        tm_str   = row[6].strip()
        opp_str  = row[7].strip()

        try:
            tm = int(tm_str)
            opp = int(opp_str)
        except ValueError:
            continue

        opp_name = TEAM_ABBR.get(opp_abbr, opp_abbr)

        ensure_team("Los Angeles Lakers")
        ensure_team(opp_name)

        if loc_str == "@":
            team_split["Los Angeles Lakers"]["away"][1] += 1
            team_split[opp_name]["home"][0] += opp
            team_split[opp_name]["home"][1] += 1
        else:
    # Lakers home opponent away
            team_split["Los Angeles Lakers"]["home"][0] += tm
            team_split["Los Angeles Lakers"]["home"][1] += 1
            team_split[opp_name]["away"][0] += opp
            team_split[opp_name]["away"][1] += 1
            
        games.append({
        "opp": opp_name,
        "win": 1 if tm > opp else 0,
        "diff": tm - opp,
        "loc": "away" if loc_str == "@" else "home"
        })

print(teams)

hfa_pts = {}
for t, s in team_split.items():
    home_sum, home_n = s["home"]
    away_sum, away_n = s["away"]
    if home_n == 0 or away_n == 0:
        hfa_pts[t] = 0.0
    else:
        hfa_pts[t] = (home_sum / home_n) - (away_sum / away_n)

train = games[0:20]
test = games[20:30]
x = []
y = []

lakers_pts = teams["Los Angeles Lakers"]

for game in train:
    opp_pts = teams.get(game["opp"])
    x.append(lakers_pts - opp_pts)
    y.append(game["win"])

# print(teams)

correct = 0
for game in test:
    r = corr(x, y)

    opp_pts = teams.get(game["opp"])

    base = (lakers_pts - opp_pts)

    l_hfa = hfa_pts.get("Los Angeles Lakers", 0.0)
    o_hfa = hfa_pts.get(game["opp"], 0.0)

    adj = (l_hfa + o_hfa) if game.get("loc") == "home" else (-l_hfa - o_hfa)
    diff = (base)*2 - adj/20
    pred = "W" if diff > 0 else "L"
    
    if (pred == "W") and (game["win"] == 1) or (pred == "L") and (game["win"] == 0):
        correct += 1 

    x.append(lakers_pts - opp_pts)
    y.append(game["win"])

    print(game["opp"], "predicted", pred, "actually", "W" if game["win"] else "L", "diff:", round(diff, 2))

print("\naccuracy:", correct, "/", len(test))