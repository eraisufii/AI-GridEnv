from grid_world import GridEnvironment, State, ACTIONS, RewardSystem
import matplotlib.pyplot as plt


##Task 6
class ReflexAgent:
    def __init__(self, env: GridEnvironment):
        self.env = env
        self.position = State(env.start[0], env.start[1])
        self.reward_system = RewardSystem()
        self.path = [self.position.to_tuple()]
        self.reached_goal = False
        self.prev_position = None
        priority_order = ["DOWN", "RIGHT", "UP", "LEFT"]
        self.ordered_actions = sorted(
            ACTIONS,
            key=lambda x: priority_order.index(x[0])
            
        )
