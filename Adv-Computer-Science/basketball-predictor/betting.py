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
            # Lakers away, opponent home
            team_split["Los Angeles Lakers"]["away"][0] += tm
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

vegas = {}

with open("vegasodds.csv", newline="") as f:
    for r in csv.DictReader(f):
        opp_abbr = (r.get("team") or "").strip()
        if not opp_abbr:
            continue
        opp = TEAM_ABBR.get(opp_abbr, opp_abbr)

        spread_txt = (r.get("spread (LAL)") or "").strip().lower().replace(" ", "")
        if spread_txt.startswith("lal"):
            spread_txt = spread_txt[3:]
        if spread_txt in (""):
            spread = 0.0
        else:
            spread = float(spread_txt)

        odds_txt = (r.get("odds") or "0").strip().lower().replace(" ", "")
        if odds_txt.startswith("lal"):
            odds_txt = odds_txt[3:]
        odds = float(odds_txt)
        vegas[opp] = (spread, odds)

bankroll = 10000.0

bets = 0
wins = 0
losses = 0

lakers_pts = teams["Los Angeles Lakers"]

for g in games:
    if g["opp"] not in vegas:
        continue

    spread, odds = vegas[g["opp"]]

    opp_pts = teams.get(g["opp"], 0.0)
    base = lakers_pts - opp_pts
    l_hfa = hfa_pts.get("Los Angeles Lakers", 0.0)
    o_hfa = hfa_pts.get(g["opp"], 0.0)
    adj = (l_hfa + o_hfa) if g["loc"] == "home" else (-l_hfa - o_hfa)
    my_margin = (base * 2) - (adj / 20)

    vegas_margin = -spread

    if (my_margin > 0) != (vegas_margin > 0):
        continue

    if my_margin <= 0:
        continue

    delta = abs(my_margin - vegas_margin)
    stake = delta ** (1/3) * 10000
    stake = min(stake, bankroll)

    if stake <= 0:
        continue

    bets += 1

    if g["win"] == 1:
        profit = stake * (odds / 100.0) if odds > 0 else stake * (100.0 / abs(odds))
        bankroll += profit
        wins += 1
    else:
        bankroll -= stake
        losses += 1

print("bets", bets, "wins", wins, "losses", losses)
print("bankroll", round(bankroll, 2), "profit", round(bankroll - 10000.0, 2))