import time, random
from typing import List, Tuple, Set, Dict, Optional


class Maze:
    def __init__(self, file: str) -> None:
        with open(file, "r") as f:
            self.maze = [list(line.strip("\n")) for line in f.readlines()]

        for r, row in enumerate(self.maze):
            for c, ch in enumerate(row):
                if ch == "A":
                    self.start = (c, r)
                elif ch == "B":
                    self.end = (c, r)

        self.max_y = len(self.maze)
        self.max_x = len(self.maze[0])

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

                if jx not in range(0, len(self.maze)) or jy not in range(
                    0, len(self.maze[0])
                ):
                    continue

                if self.maze[jy][jx] == "B":
                    path[j] = (x, y)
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
                    path[j] = (x, y)
                    q.append(j)

    def neighbors(self, x: int, y: int) -> List[Tuple[int, int]]:
        cand = [(x, y + 1), (x + 1, y), (x, y - 1), (x - 1, y)]
        random.shuffle(cand)
        res = []
        for i, j in cand:
            if 0 <= i < self.max_x and 0 <= j < self.max_y:
                res.append((i, j))
        return res

    def next_step(self, start: Tuple[int, int], goal: Tuple[int, int], blocked: Optional[Set[Tuple[int, int]]] = None,
    ) -> Optional[Tuple[int, int]]:
        if start == goal:
            return start
        if blocked is None:
            blocked = []
        q = [start]
        came_from: Dict[Tuple[int, int], Optional[Tuple[int, int]]] = {start: None}

        def walkable(pos: Tuple[int, int]) -> bool:
            x, y = pos
            if pos in blocked:
                return False
            ch = self.maze[y][x]
            return ch in (" ", "A", "B")

        while q:
            cx, cy = q.pop(0)
            for nx, ny in self.neighbors(cx, cy):
                if (nx, ny) not in came_from and walkable((nx, ny)):
                    came_from[(nx, ny)] = (cx, cy)
                    if (nx, ny) == goal:
                        step = (nx, ny)

                        while came_from[step] is not None and came_from[step] != start:
                            step = came_from[step]
                        return step
                    q.append((nx, ny))
        return None

    def render(self, player: Tuple[int, int], ai: Tuple[int, int]) -> str:
        lines: List[str] = []
        for y, row in enumerate(self.maze):
            line_chars: List[str] = []
            for x, ch in enumerate(row):
                if (x, y) == player:
                    line_chars.append("P")
                elif (x, y) == ai:
                    line_chars.append("i")
                else:
                    line_chars.append(ch)
            lines.append(" " + "".join(line_chars))
        return "\n".join(lines)

    def walkable2(self, pos: Tuple[int, int]) -> bool:
        return self.maze[pos[1]][pos[0]] in (" ", "A", "B")

    def simulate_race(self, delay: float = 0.1) -> None:
        player = self.start
        ai = self.end
        player_done = False
        ai_done = False
        frame = 0

        while True:
            frame += 1
            if not player_done:
                p_next = self.next_step(player, self.end, blocked={ai})
                if p_next is not None and p_next != player:
                    player = p_next
                if player == self.end:
                    player_done = True

            if not ai_done:
                a_next = self.next_step(ai, self.start, blocked={player})
                if a_next is None or a_next == ai:
                    cand = []
                    for nx, ny in self.neighbors(ai[0], ai[1]):
                        if (nx, ny) != player and self.walkable2((nx, ny)):
                            cand.append((nx, ny))
                    if cand:
                        px, py = player
                        cand.sort(
                            key=lambda p: abs(p[0] - px) + abs(p[1] - py), reverse=True
                        )
                        a_next = cand[0]
                if a_next is not None and a_next != ai:
                    ai = a_next
                if ai == self.start:
                    ai_done = True

            print(self.render(player, ai))
            status = [""]
            if player_done:
                status.append("Player reached B")
            if ai_done:
                status.append("AI reached A")

            print(f"\nFrame {frame}:" + " | ".join(status) + "\n")
            time.sleep(delay)

            if player_done and ai_done:
                break

        print(self.render(player, ai))
        print("\nFinished\n")


if __name__ == "__main__":

    maze = Maze("maze.txt")

    sol, visited = maze.breadthfirst()

    print("Maze Start: ", maze.start)
    print("Maze End: ", maze.end, "\n")

    print(
        "Places Visited: \n \n", " ".join([f"({x}, {y})" for (x, y) in visited]), "\n"
    )

    print("Maze Solution:")

    print(
        "\n",
        "\n".join(
            [
                " "
                + "".join(
                    [
                        ch if ch in ["A", "B", "#"] or not (i, j) in sol else "*"
                        for i, ch in enumerate(row)
                    ]
                )
                for j, row in enumerate(maze.maze)
            ]
        ),
        "\n",
    )

    maze.simulate_race() 