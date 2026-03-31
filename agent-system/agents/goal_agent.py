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

# task 11: implement goal-based agent
class GBAgent:
    def __init__(self, env: GridEnvironment):
        self.env = env
        self.position = State(env.start[0], env.start[1])
        self.goal = env.goal

        self.reward_system = RewardSystem()

        self.path = []
        self.path_index = 0
        self.reached_goal = False
        self.steps = 0

    def plan_path(self):
        path = bfs(self.position.to_tuple(), self.goal, self.env)

        if not path:
            print("No path found")
            return False

        self.path = [tuple_to_state(p) for p in path]
        self.path_index = 0
        return True
    
     # task 13: movement using BFS
    def move(self):
        if not self.path or self.path_index >= len(self.path):
            if not self.plan_path():
                return False

        next_state = self.path[self.path_index]

        if not self.env.is_valid(next_state.to_tuple()):
            print("Blocked → replanning")
            self.path = []
            return False

        self.position = next_state
        self.path_index += 1
        self.steps += 1

        if self.position.to_tuple() == self.goal:
            self.reached_goal = True

        self.reward_system.step(
            hit_obstacle=False,
            reached_goal=self.reached_goal
        )

        return True

    def render_step(self):
        self.env.update_visualization(self.position.to_tuple())

    # task 14: run method
    def run(self, visualize=True):
        if visualize:
            self.env.setup_visualization()

        while not self.reached_goal and self.reward_system.moves_made < self.reward_system.max_moves:
            moved = self.move()
            if not moved:
                break

            if visualize:
                self.render_step()

        if visualize:
            self.env.update_visualization(self.position.to_tuple())
            plt.show()
    
    # task 15: performance evaluation
    def get_performance(self):
        return {
            "steps": self.reward_system.moves_made,
            "score": self.reward_system.get_score(),
            "reached_goal": self.reached_goal
        }
        }
