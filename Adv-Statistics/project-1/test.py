with open("database.csv", "r") as f:
    maze = [list(line.strip("\n")) for line in f.readlines()]