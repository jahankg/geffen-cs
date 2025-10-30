locations = [
['#', '#', '#', '#', '#', 'B', '#', '#', '#', '#', '#', '#', '#', '#', 'B', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
['#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', 'B', '#', '#', '#', '#', 'B', '#', '#', '#', '#', '#', '#'],
['#', '#', '#', '#', '#', '#', '#', '#', 'H', '#', '#', '#', '#', '#', '#', '#', '#', '#', 'B', '#', '#', 'B', '#', '#'],
['#', '#', '#', '#', 'B', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
['#', '#', '#', '#', '#', '#', '#', 'B', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', 'B', '#', '#'],
['#', '#', '#', '#', 'B', '#', '#', '#', '#', '#', 'H', '#', '#', '#', 'B', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
['#', '#', '#', '#', '#', 'B', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
['#', 'B', 'B', '#', '#', '#', '#', '#', '#', '#', 'H', '#', '#', '#', '#', '#', '#', '#', '#', 'B', '#', '#', '#', '#'],
['#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', 'B', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
['#', '#', '#', 'H', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', 'B', '#', '#', '#', '#'],
['#', '#', '#', '#', '#', '#', 'B', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
['#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', 'H', '#', '#', '#'],
['#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', 'B', '#', '#', '#', '#', '#', '#', '#', '#', '#']
]

 
class Maze:
    def __init__(self, locations: list[list[str]]) -> None:
        self.locations = locations
        self.buildings = [(y,x) for x in range(len(self.locations[0])) for y in range(len(locations)) if self.locations[y][x] == 'B']
        # self.hospitals = [(y,x) for x in range(len(self.locations[0])) for y in range(len(locations)) if self.locations[y][x] == 'H']
        self.queue = [(y,x) for x in range(len(self.locations[0])) for y in range(len(locations)) if self.locations[y][x] == 'H']
       
    def run(self) -> None:     
        while self.queue:
            y,x = self.queue.pop(0)
            if self.locations[y][x] != 'H':
                print("error")
                return

            costBefore = self.costCalc()
            self.locations[y][x] = '#'
            costs = {}

            for ny,nx in [(y+1,x),(y-1,x),(y,x+1),(y,x-1), (y,x)]:
                if not (0 <= ny < len(self.locations) and 0 <= nx < len(self.locations[0])):
                    continue
                if self.locations[ny][nx] != '#':
                    continue
                

                costs[ny,nx] = 0
                for by,bx in self.buildings:
                    cellCost = 1000000
                    for cy, cx in [(y2,x2) for x2 in range(len(self.locations[0])) for y2 in range(len(self.locations)) if self.locations[y2][x2] == 'H']+[(ny,nx)]:
                        if abs(cy - by) + abs(cx - bx) < cellCost:
                            cellCost = abs(cy - by) + abs(cx - bx)
                    costs[ny,nx] += cellCost

            moveTo = min(costs, key=costs.get)

            self.locations[moveTo[0]][moveTo[1]] = 'H'
            if self.costCalc() < costBefore:
                self.queue.append((moveTo))
            else:
                self.locations[moveTo[0]][moveTo[1]] = '#'
                self.locations[y][x] = 'H'
                
    
    def costCalc(self) -> int:
        finalCost = 0
        cellCost = 10000
        for by,bx in self.buildings:
                cellCost = 1000000
                for cy, cx in [(y,x) for x in range(len(self.locations[0])) for y in range(len(self.locations)) if self.locations[y][x] == 'H']:
                    cost = abs(cy - by) + abs(cx - bx)
                    if cost < cellCost:
                        cellCost = cost
                finalCost+=cellCost
        return finalCost
    
    def print(self) -> None:
        for row in self.locations:
            print("".join(row))

if __name__ == "__main__":

    maze = Maze(locations)
    print("Starting cost:", maze.costCalc())
    maze.print()
    maze.run()
    print("/n")
    maze.print()
    print("Final cost:", maze.costCalc())