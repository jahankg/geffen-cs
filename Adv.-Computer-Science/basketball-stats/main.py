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

teams = {}
import csv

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

        if first != "":
            try:
                int(first)
            except ValueError:
                continue

        team_name = row[1].replace("*", "").strip()
        if team_name.lower() == "league average":
            continue

        try:
            pts = float(row[-1])
        except (ValueError, IndexError):
            continue

        teams[team_name] = pts

games = []

import csv

games = []

with open("gamedata.csv") as f:

    for row in csv.reader(f):
        if not row:
            continue

        try:
            int(row[0])
        except (ValueError, IndexError):
            continue

        if len(row) < 9:
            continue

        opp_abbr = row[4].strip()
        tm_str   = row[6].strip()
        opp_str  = row[7].strip()

        try:
            tm = int(tm_str)
            opp = int(opp_str)
        except ValueError:
            continue

        opp_name = TEAM_ABBR.get(opp_abbr, opp_abbr)

        games.append({
            "opp": opp_name,
            "win": 1 if tm > opp else 0,
            "diff": tm - opp
        })

print(teams)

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

train = games[0:20]
test = games[20:30]
x = []
y = []

lakers_pts = teams["Los Angeles Lakers"]

for game in train:
    opp_pts = teams.get(game["opp"])
    if opp_pts is None:
        continue
    x.append(lakers_pts - opp_pts)
    y.append(game["win"])

print(teams)
correct = 0
for game in test:
    r = corr(x, y)

    opp_pts = teams.get(game["opp"])
    if opp_pts is None:
        continue

    diff = (lakers_pts - opp_pts) * 2
    pred = "W" if diff > 0 else "L"
    if (pred == "W") and (game["win"] == 1) or (pred == "L") and (game["win"] == 0):
        correct += 1 

    x.append(lakers_pts - opp_pts)
    y.append(game["win"])

    print(game["opp"], "predicted", pred, "actually", "W" if game["win"] else "L", "diff:", round(diff, 2))

print()
print("accuracy:", correct, "/", len(test))