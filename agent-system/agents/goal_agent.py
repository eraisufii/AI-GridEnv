from grid_world import GridEnvironment, State, ACTIONS, RewardSystem
from collections import deque
import matplotlib.pyplot as plt

# task 12: implement BFS algorithm
# bfs function
def bfs(start, goal, env):
    start = (start[0], start[1])
    goal = (goal[0], goal[1])

    visited = set()
    queue = deque()
    parent = {}

    queue.append(start)
    visited.add(start)

    while queue:
        current = queue.popleft()

        if current == goal:
            path = []
            while current != start:
                path.append(current)
                current = parent[current]
            path.append(start)
            path.reverse()
            return path

        for name, (dr, dc) in ACTIONS:
            neighbor = (current[0] + dr, current[1] + dc)

            if env.is_valid(neighbor) and neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return []


def tuple_to_state(pos):
    return State(pos[0], pos[1])
