from collections import deque

def find_nearest_parking(grid):
    rows=len(grid), cols=len(grid[0]) if rows>0 else 0
    if rows<10 or cols<10:
        return "Error: The parking grid must be at least 10x10 in size.", 0, []
    start=None
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]=='E':
                start=(r, c)
                break
        if start:
            break
    if not start:
        return "No entrance (E) found in the grid.", 0, []
    queue=deque([start])
    vis={start}
    parent={start: None}
    dirs=[(-1, 0), (1, 0), (0, -1), (0, 1)]
    while queue:
        r, c=queue.popleft()
        if grid[r][c]='A':
            route=[]
            curr=(r, c)
            while curr is not None:
                route.append(curr)
                curr=parent[curr]
            route.reverse()
            return (r, c), len(route)-1, route
        for dr, dc in dirs:
            nr, nc=r+dr, c+dc
            if 0<=nr<rows and 0<=nc<cols:
                if (nr, nc) not in vis and grid[nr][nc] not in ['X', 'O']:
                    vis.add((nr, nc))
                    parent[(nr, nc)]=(r, c)
                    queue.append((nr, nc))
    return None, 0, []


parking=[
    ['E', 'R', 'R', 'X', 'R', 'R', 'R', 'O', 'R', 'X'],
    ['X', 'X', 'R', 'R', 'R', 'X', 'R', 'R', 'R', 'R'],
    ['R', 'R', 'R', 'X', 'O', 'R', 'X', 'X', 'R', 'X'],
    ['R', 'X', 'O', 'R', 'R', 'R', 'R', 'R', 'R', 'R'],
    ['R', 'R', 'R', 'R', 'X', 'X', 'O', 'X', 'R', 'X'],
    ['X', 'X', 'X', 'R', 'R', 'R', 'R', 'R', 'R', 'R'],
    ['R', 'R', 'O', 'X', 'X', 'R', 'X', 'O', 'R', 'A'],
    ['R', 'X', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'R'],
    ['R', 'R', 'R', 'X', 'O', 'X', 'X', 'X', 'R', 'X'],
    ['A', 'R', 'X', 'R', 'R', 'R', 'R', 'A', 'R', 'R']

space, steps, route=find_nearest_parking(parking)

if isinstance(space, str):
    print(space)
elif space:
    print(f"Nearest available parking space: {space}")
    print(f"Number of movements required: {steps}")
    print(f"Route: {' -> '.join([str(pos) for pos in route])}")
else:
    print("No available parking spaces can be reached.")
