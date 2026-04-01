import os
import pandas as pd

from grid_world import GridEnvironment
from goal_agent import GBAgent
from reflex_agent import ReflexAgent


class ExperimentRunner:
    def __init__(self, runs=10):
        self.runs = runs

    def run(self):
        gb_results = []
        reflex_results = []

        for i in range(self.runs):

            # Goal-Based Agent
            env1 = GridEnvironment()
            gb = GBAgent(env1)
            gb.run(visualize=False)
            p1 = gb.get_performance()

            gb_results.append({
                "run": i,
                "agent": "GoalBased",
                "steps": p1["steps"],
                "score": p1["score"],
                "reached_goal": p1["reached_goal"]
            })

            # Reflex Agent
            env2 = GridEnvironment()
            rf = ReflexAgent(env2)
            rf.run(visualize=False)
            p2 = rf.get_performance()

            reflex_results.append({
                "run": i,
                "agent": "Reflex",
                "steps": p2["steps"],
                "score": p2["score"],
                "reached_goal": p2["reached_goal"]
            })

        # saves results for later use
        self.save_results(gb_results, reflex_results)

    def save_results(self, gb, rf):
        os.makedirs("data", exist_ok=True)

        combined = gb + rf
        file_path = os.path.join("data", "results.csv")

        ##overwrites file each run
        pd.DataFrame(combined).to_csv(file_path, index=False, mode='w')
        print(f"Results saved to {file_path} ")



def load_results():
    file_path = os.path.join("data", "results.csv")
    return pd.read_csv(file_path)


