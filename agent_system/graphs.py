import pandas as pd
import matplotlib.pyplot as plt



def plot_steps(file_path="data/results.csv"):
    # loads the CSV file into a DataFrame
    df = pd.read_csv(file_path)

    # filters data for each agent
    gb = df[df["agent"] == "GoalBased"].copy()
    rf = df[df["agent"] == "Reflex"].copy()

    
    gb["run"] = gb["run"] + 1
    rf["run"] = rf["run"] + 1

    plt.figure()

    # Plot steps for agents
    plt.plot(gb["run"], gb["steps"], marker='o', label="GoalBased")
    plt.plot(rf["run"], rf["steps"], marker='o', label="Reflex")

    plt.xlabel("Run")
    plt.ylabel("Steps")
    plt.title("Steps Taken by Each Agent")

    plt.xticks(range(1, 11))
    plt.yticks(range(0, 301, 50))
    plt.ylim(0, 260)

    plt.legend()


    plt.show()
