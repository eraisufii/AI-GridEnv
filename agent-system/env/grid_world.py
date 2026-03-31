import numpy as np
import matplotlib.pyplot as plt
import random
from matplotlib.colors import ListedColormap, BoundaryNorm

# grid class
class GridEnvironment:
    def __init__(self, grid_size=(20, 20), start=(0, 0), goal=(19, 19), num_obstacles=100):
        self.grid_size = grid_size
        self.start = start
        self.goal = goal
        self.num_obstacles = num_obstacles
        self.grid = None
        self.reset()
    
    def create_path(self):

        r, c = self.start
        goal_r, goal_c = self.goal
        
        path = [(r, c)]
        
        while (r, c) != (goal_r, goal_c):
            if r < goal_r and c < goal_c:
                if random.random() < 0.5:
                    r += 1
                else:
                    c += 1
            elif r < goal_r:
                r += 1
            elif c < goal_c:
                c += 1
            
            path.append((r, c))
        
        return set(path)  

    def generate_obstacles(self, protected_cells):
        """Places obstacles but never on the guaranteed path"""
        obstacles_placed = 0
        
        while obstacles_placed < self.num_obstacles:
            row = random.randint(0, self.grid.shape[0] - 1)
            col = random.randint(0, self.grid.shape[1] - 1)
            
            if (row, col) not in protected_cells and self.grid[row, col] == 0:
                self.grid[row, col] = 1
                obstacles_placed += 1
    
    #resets grid to start point
    def reset(self):
        self.grid = np.zeros(self.grid_size, dtype=int)

        protected_cells = self.create_path()
        
        self.generate_obstacles(protected_cells)
        
        self.start_accessible = True
        self.goal_accessible = True

    #visualization function for simulate realtime moving in grid
    def get_display_grid(self):
        grid_display = self.grid.copy()
        grid_display[self.start[0], self.start[1]] = 2
        grid_display[self.goal[0], self.goal[1]] = 3
        return grid_display
    
    def setup_visualization(self):
        self.fig, self.ax = plt.subplots(figsize=(8, 8))

        colors = ['white', 'steelblue', 'coral', 'limegreen', 'yellow']
        self.cmap = ListedColormap(colors)

        self.norm = BoundaryNorm(boundaries=[0, 1, 2, 3, 4, 5], ncolors=len(colors))

        grid_display = self.get_display_grid()


        self.img = self.ax.imshow(
            grid_display,
            origin='upper',
            cmap=self.cmap,
            norm=self.norm   
        )


        self.ax.grid(True, which='both', color='lightgray', linestyle='-', linewidth=0.5)
        self.ax.set_xticks(np.arange(-0.5, self.grid_size[1], 1))
        self.ax.set_yticks(np.arange(-0.5, self.grid_size[0], 1))
        self.ax.set_xticklabels([])
        self.ax.set_yticklabels([])
        self.ax.tick_params(length=0)

        self.ax.set_title('Grid Environment', fontsize=14)

        plt.tight_layout()


    def update_visualization(self, agent_position):
        grid_display = self.get_display_grid()

        
        grid_display[agent_position[0], agent_position[1]] = 4

        self.img.set_data(grid_display)
        plt.pause(0.07)

    ###task 4

    def is_valid(self, position):
        """Checks if a position is inside the grid and not an obstacle"""
        row, col = position
        
        # checks bounds
        if row < 0 or row >= self.grid.shape[0]:
            return False
        if col < 0 or col >= self.grid.shape[1]:
            return False
        
        # check obstacle
        if self.grid[row, col] == 1:
            return False
        
        return True   

    ###task 5

    def get_valid_neighbors(self, position):

        """ Rteturns all valid neighboring positions with no diagonals """
        row, col = position

        possible_moves = [
            (row - 1, col),  # UP
            (row + 1, col),  # DOWN
            (row, col - 1),  # LEFT
            (row, col + 1)   # RIGHT
        ]

        valid_neighbors = []

        for move in possible_moves: 
            if self.is_valid(move):
                valid_neighbors.append(move)

        return valid_neighbors




###task 2

class State:
    def __init__(self, row, col):
        self.row = row
        self.col = col

    def to_tuple(self):
        return (self.row, self.col)

ACTIONS = [
    ("UP", (-1, 0)),
    ("DOWN", (1, 0)),
    ("LEFT", (0, -1)),
    ("RIGHT", (0, 1))
]

###task 3

class RewardSystem:
    def __init__(self, max_moves=250):
        self.max_moves = max_moves
        self.score = max_moves
        self.moves_made = 0

    def step(self, hit_obstacle=False, reached_goal=False):
        self.moves_made += 1
        self.score -= 1  

        if hit_obstacle:
            self.score -= 5  

        if reached_goal:
            self.score += 100  

        return self.score

    def get_score(self):
        return self.score
    
