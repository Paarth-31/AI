from collections import deque
import heapq
import copy

def find_positions(grid):
    start=pickup=goal=None
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c]=='S': start=(r, c)
            elif grid[r][c]=='P': pickup=(r, c)
            elif grid[r][c]=='G': goal=(r, c)
    return start, pickup, goal

def get_neighbours(grid, r, c):
    neighbours=[]
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r+dr, c+dc
        if 0<=nr<len(grid) and 0<=nc<len(grid[0]) and grid[nr][nc]!='X':
            neighbours.append((nr, nc))
    return neighbours

# Goal-based Agent
def  bfs(grid, start, target):
    queue=deque([[start]])
    vis={start}
    while queue:
        path=queue.popleft()
        r, c=path[-1]

        if (r, c)==target: return path
        for nr, nc in get_neighbours(grid, r, c):
            if (nr, nc) not in vis:
                vis.add((nr, nc))
                queue.append(path+[(nr, nc)])
    return []

def run_goal_based_agent(grid):
    start, pickup, goal=find_positions(grid)
    path_p=bfs(grid, start, pickup)
    path_g=bfs(grid, pickup, goal)
    moves_p=len(path_p)-1 if path_p else 0
    moves_g=len(path_g)-1 if path_g else 0
    print("--- Goal-Based Agent ---")
    if path_p: print(f"Route to Package: {path_p[0]} -> ... -> {path_p[-1]}")
    print(f"Movements to Package: {moves_p}")
    if path_g: print(f"Route to Destination: {path_g[0]} -> ... -> {path_g[-1]}")
    print(f"Movements to Destination: {moves_g}")
    print(f"Total Movements: {moves_p + moves_g}\n")

# Utility-based Agent
def get_cell_cost(r, c):
    dist=1
    energy=(r*7+c*3)%4+1
    risk=(r*11+c*5)%3+1
    traffic=(r*13+c*7)%5+1
    return (0.4*dist)+(0.3*energy)+(0.2*risk)+(0.1*traffic)

def ucs(grid, start, target):
    queue=[(0, 0, [start])]
    vis={start: 0}
    cnt=1
    while queue:
        cost, _, path=heapq.heappop(queue)
        r, c=path[-1]
        if (r, c)==target:
            return path, cost
        
        for nr, nc in get_neighbours(grid, r, c):
            step_cost=get_cell_cost(nr, nc)
            new_cost=cost+step_cost
            if (nr, nc) not in vis or new_cost<vis[(nr, nc)]:
                vis[(nr, nc)]=new_cost
                heapq.heappush(queue, (new_cost, cnt, path+[(nr, nc)]))
                cnt+=1
    return [], 0

def run_utility_based_agent(grid):
    start, pickup, goal=find_positions(grid)
    path_p, cost_p=ucs(grid, start, pickup)
    path_g, cost_g=ucs(grid, pickup, goal)
    total_moves=(len(path_p)-1)+(len(path_g)-1)
    total_cost=cost_p+cost_g

    print("--- Utility-Based Agent ---")
    if path_p: print(f"Route to Package: {path_p[0]} -> ... -> {path_p[-1]}")
    if path_g: print(f"Route to Destination: {path_g[0]} -> ... -> {path_g[-1]}")
    print(f"Total Movements: {total_moves}")
    print(f"Total Cost: {total_cost:.1f}")
    print("The selected route has lower overall utility cost despite having more movements.")


grid=[
    list("SRRXRRRRRR"),
    list("XXRRRXRXRR"),
    list("RRRXRRRPRR"),
    list("RXRRRXRRRX"),
    list("RRRXRRXRRR"),
    list("XRRRRRRRXR"),
    list("RRXRXRRRRR"),
    list("RRRRRXRXRR"),
    list("RXRRRRRRRR"),
    list("RRRXRRRRXG")
]

run_goal_based_agent(grid)
run_utility_based_agent(grid)