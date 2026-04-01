import matplotlib.pyplot as plt
from grid_world import GridEnvironment
from goal_agent import GBAgent
from reflex_agent import ReflexAgent

#task 20
def run_both_agents():
    plt.ion() 

    env1 = GridEnvironment()
    gba_agent = GBAgent(env1)

    print("Running Goal-Based Agent...")
    gba_agent.run(visualize=True)

    plt.show(block=False)
    plt.pause(2)
    plt.close()

    print("Goal-Based Agent results:")
    print(gba_agent.get_performance())

    env2 = GridEnvironment()
    reflex_agent = ReflexAgent(env2)

    print("Running Reflex Agent...")
    reflex_agent.run(visualize=True)

    plt.show(block=False)
    plt.pause(2)
    plt.close()

    print("Reflex Agent results:")
    print(reflex_agent.get_performance())

    plt.ioff()


run_both_agents()