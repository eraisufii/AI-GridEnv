
import matplotlib.pyplot as plt
from csvrunner import ExperimentRunner
from graphs import plot_steps, plot_rewards, plot_success


#task 20
def main():
    plt.ion() 

    runner = ExperimentRunner(runs=10)
    runner.run()

    file_path = "data/results.csv"

   
    plot_steps(file_path)
    plt.show(block=False)
    plt.pause(5)
    plt.close()

    plot_rewards(file_path)
    plt.show(block=False)
    plt.pause(5)
    plt.close()

    plot_success(file_path)
    plt.show(block=False)
    plt.pause(5)
    plt.close()

    plt.ioff()


main()
