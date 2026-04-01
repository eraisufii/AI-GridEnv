import pandas as pd
import matplotlib.pyplot as plt


##task 17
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

###task 19
def plot_success(file_path="data/results.csv"):
    df = pd.read_csv(file_path)

    agents = df["agent"].unique()

    # create 2 charts side by side
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))

    colors = ["#4CAFAF", "#F44336"]  

    for ax, agent in zip(axes, agents):
        data = df[df["agent"] == agent]

        success = data["reached_goal"].sum()
        failure = len(data) - success

        ax.pie(
            [success, failure],
            labels=["Success", "Failure"],
            colors=colors,
            startangle=90,
            wedgeprops={"width": 0.4}
        )

        ax.set_title(agent)

    fig.legend(["Success", "Failure"], loc="center right")

    fig.suptitle("Success Rate Comparison")

    plt.tight_layout()
    plt.show()
    