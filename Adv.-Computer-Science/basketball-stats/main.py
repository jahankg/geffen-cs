teams = {}
f = open("averages.csv")
for line in f:
    stripped = line.strip().split(",")
    teams[stripped[1].replace("*", "").strip()] = float(stripped[-1])
f.close()

games = []
f = open("gamedata.csv")
for line in f:
    stripped = line.strip().split(",")
    tm = int(stripped[4])
    opp = int(stripped[5])
    games.append({
        "opp": stripped[2].strip(),
        "win": 1 if tm > opp else 0,
        "diff": tm - opp
    })
f.close()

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

# points vs win/loss correlation
for game in train:
    x.append(lakers_pts - teams[game["opp"]])
    y.append(game["win"])

r = corr(x, y)

# print("r =", round(r, 3))
# print()

correct = 0
for game in test:
    diff = abs(r) * (lakers_pts - teams[game["opp"]])
    pred = "W" if diff > 0 else "L"
    if (pred == "W") and (game["win"] == 1) or (pred == "L") and (game["win"] == 0):
        correct += 1 
    print(game["opp"], "predicted", pred, "actually", "W" if game["win"] else "L")

print()
print("accuracy:", correct, "/", len(test))

#yo mr ryun this thing is pretty good im gonna place a bet with it.
#haha just kidding