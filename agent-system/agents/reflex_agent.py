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

##Task 7
    def choose_action(self):

        current_pos = self.position.to_tuple()
        current_distance = abs(current_pos[0] - self.env.goal[0]) + abs(current_pos[1] - self.env.goal[1])

        best_move = None
        best_distance = current_distance
        fallback = None

        for name, (dr, dc) in self.ordered_actions:
            new_row = self.position.row + dr
            new_col = self.position.col + dc
            new_pos = (new_row, new_col)

            if not self.env.is_valid(new_pos):
                continue

            if self.prev_position and new_pos == self.prev_position.to_tuple():
                continue

            new_distance = abs(new_row - self.env.goal[0]) + abs(new_col - self.env.goal[1])

            if new_distance < best_distance:
                best_distance = new_distance
                best_move = State(new_row, new_col)

            if fallback is None:
                fallback = State(new_row, new_col)

     
        return best_move if best_move else (fallback if fallback else self.position)


##Task 8
    def move(self):
        new_state = self.choose_action()

        new_pos_tuple = new_state.to_tuple()

        if not self.env.is_valid(new_pos_tuple):
            hit_obstacle = True
        else:
            hit_obstacle = False
            self.prev_position = self.position
            self.position = new_state


        if self.position.to_tuple() == self.env.goal:
            self.reached_goal = True

        self.reward_system.step(
            hit_obstacle=hit_obstacle,
            reached_goal=self.reached_goal
        )



##Task  9
    def render_step(self):
        self.env.update_visualization(self.position.to_tuple())

    def run(self, visualize=True):
        if visualize:
            self.env.setup_visualization()

        while self.reward_system.moves_made < self.reward_system.max_moves:
            self.move()

            if visualize:
                self.render_step()

            if self.reached_goal:
                break

     
     
        if visualize:
            self.env.update_visualization(self.position.to_tuple())
            plt.show()



##Task 10
    def get_performance(self):
       
        return {
            "steps": self.reward_system.moves_made,
            "score": self.reward_system.get_score(),
            "reached_goal": self.reached_goal
        }