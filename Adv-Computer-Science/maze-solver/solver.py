class Maze:
    def __init__(self, file: str) -> None:
        with open(file, "r") as f:
            self.maze = [list(line.strip("\n")) for line in f.readlines()]

        for r, row in enumerate(self.maze):
            for c, ch in enumerate(row):
                if ch == "A":
                    self.start = (c, r) if ch in "A" else None
                elif ch == "B":
                    self.end = (c, r)

    def breadthfirst(self) -> tuple[list[tuple[int, int]], set[tuple[int, int]]]:
        q = [self.start]
        path = {}

        while q:
            x = q[0][0]
            y = q[0][1]
            
            q.pop(0)

            for j in [(x, y + 1), (x + 1, y), (x, y - 1), (x - 1, y)]:
                jx = j[0]
                jy = j[1]

                if jx not in range(0, len(self.maze)) or jy not in range(0, len(self.maze[0])):
                    continue
                
                if self.maze[jy][jx] == "B":
                    path[j] = (x,y)
                    ch = self.end
                    sol = [ch]
                    
                    while True:

                        if self.maze[ch[1]][ch[0]] != "A":
                            ch = path[ch]
                            sol = [ch] + sol

                        if self.maze[ch[1]][ch[0]] == "A":
                            return sol, path.keys()

                elif (
                    self.maze[j[1]][j[0]] == " " and j not in q and j not in path.keys()
                ):
                    path[j] = (x,y)
                    q.append(j)
            


if __name__ == "__main__":

    maze = Maze("maze.txt")
    
    sol, visited = maze.breadthfirst()
    
    print("Maze Start: ", maze.start)
    print("Maze End: ", maze.end, "\n")

    print("Places Visited: \n \n", " ".join([f"({x}, {y})" for (x, y) in visited]), "\n")

    print("Maze Solution:")
    
    print("\n","\n".join([" "+"".join([ch if ch in ["A", "B", "#"] or not (i,j) in sol else "*" for i, ch in enumerate(row)]) for j, row in enumerate(maze.maze)]),"\n")