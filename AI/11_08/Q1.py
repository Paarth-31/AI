import random
import copy

def get_valid_neighbours(grid, r, c):
    neighbours=[]
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r+dr, c+dc
        if 0<=nr<len(grid) and 0<=nc<len(grid[0]) and grid[nr][nc]!='X':
            neighbours.append((nr, nc))
    return neighbours

class SimpleReflexAgent:
    def __init__(self, grid):
        self.grid=copy.deepcopy(grid)
        self.r, self.c=next((i, j) for i, row in enumerate(self.grid) for j, col in enumerate(row) if col=='S')
        self.cleaned=0
        self.movements=0
        self.actions=0
        self.vis_cnt={}

    def run(self, max_actions=200):
        total=sum(row.count('D') for row in self.grid)
        while self.actions<=max_actions and self.cleaned<total:
            self.vis_cnt[(self.r, self.c)]=self.vis_cnt.get((self.r, self.c), 0)+1
            #Action: Clean if dirty
            if self.grid[self.r][self.c]=='D':
                self.grid[self.r][self.c]='C'
                self.cleaned+=1
                self.actions+=1
                continue
            #Action: Move randomly
            neighbours=get_valid_neighbours(self.grid, self.r, self.c)
            if not neighbours:
                break
            self.r, self.c=random.choice(neighbours)
            self.movements+=1
            self.actions+=1

        repeated=sum(v-1 for v in self.vis_cnt.values() if v>1)
        return self.cleaned, self.movements, self.actions, repeated, self.grid

class ModelBasedReflexAgent:
    def __init__(self, grid):
        self.grid=copy.deepcopy(grid)
        self.r, self.c=next((i, j) for i, row in enumerate(self.grid) for j, col in enumerate(row) if col=='S')
        self.cleaned=0
        self.movements=0
        self.actions=0
        self.vis=set()
        self.vis_cnt={}

    def run(self, max_actions=500):
        total=sum(row.count('D') for row in self.grid)
        while self.actions<=max_actions and self.cleaned<total:
            self.vis.add((self.r, self.c))
            self.vis_cnt[(self.r, self.c)]=self.vis_cnt.get((self.r, self.c), 0)+1
            # Action: Clean if dirty
            if self.grid[self.r][self.c]=='D':
                self.grid[self.r][self.c]='C'
                self.cleaned+=1
                self.actions+=1
                continue

            neighbours=get_valid_neighbours(self.grid, self.r, self.c)
            if not neighbours:
                break
            # Internal State: Prefer unvisited cells
            unvis=[n for n in neighbours if n not in self.vis]
            if unvis:
                self.r, self.c=unvis[0]
            else:
                self.r, self.c=random.choice(neighbours)
            self.movements+=1
            self.actions+=1

        repeated=sum(v-1 for v in self.vis_cnt.values() if v>1)
        return self.cleaned, self.movements, self.actions, repeated, self.grid

grid=[
    list("SCDCXCCDCC"),
    list("CXCCCCXCDC"),
    list("DCCXDCCCCC"),
    list("CCXCCCDXCC"),
    list("CDCCXCCCCD"),
    list("CCCDCCXCCC"),
    list("XCCCCDCCXC"),
    list("CCDXCCCDCC"),
    list("CXCCDCCCCC"),
    list("DCCCCXCCDC")
]

# Simple Reflex Agent
simple_agent=SimpleReflexAgent(grid)
s_cleaned, s_moves, s_actions, s_repeated, s_grid=simple_agent.run(max_actions=500)
print("--- Simple Reflex Agent ---")
print(f"Dirty cells cleaned: {s_cleaned}")
print(f"Movements: {s_moves}")
print(f"Total actions: {s_actions}")
print(f"Repeated visits: {s_repeated}\n")

# Model-Based Reflex Agent
model_agent=ModelBasedReflexAgent(grid)
m_cleaned, m_moves, m_actions, m_repeated, m_grid=model_agent.run(max_actions=500)
print("--- Model Based Reflex Agent ---")
print(f"Dirty cells cleaned: {m_cleaned}")
print(f"Movements: {m_moves}")
print(f"Total actions: {m_actions}")
print(f"Repeated visits: {m_repeated}")