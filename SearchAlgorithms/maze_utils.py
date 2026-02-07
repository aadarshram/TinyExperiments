
# Imports
import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

from planning_utils import Problem

def install_maze_dataset():
    """
    Installs the maze dataset from Kaggle.
    """
    import kagglehub
    import os
    
    # Default download is .cache. We move it to current dir
    # Set cache directory to current directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    os.environ['KAGGLEHUB_CACHE'] = current_dir
    
    # Download latest version
    path = kagglehub.dataset_download("mexwell/maze-dataset")
    print("Path to dataset files:", path)

def visualize_maze(file_path, solution=None, save_path=None):
    array = np.loadtxt(file_path, dtype=int)

    fig, ax = plt.subplots(figsize=(10,10))
    # Border color- white
    fig.patch.set_edgecolor('white')
    fig.patch.set_linewidth(0)

    ax.imshow(array, cmap=plt.cm.binary, interpolation='nearest') # 1s are walls, 0s are cells

    # By default, start is at top-left and end is at bottom-right- Mark them with green and blue respectively
    ax.scatter(0, 0, color='green', s=100, label='Start')
    ax.scatter(array.shape[1]-1, array.shape[0]-1, color='blue', s=100, label='End')
    ax.legend(loc='upper right')

    # Plot solution path if exists
    if solution is not None:
        if not isinstance(solution, np.ndarray):
            solution = np.array(solution)
        ax.plot(solution[:, 0], solution[:, 1], color='red', linewidth=2)
    
    ax.set_xticks([])
    ax.set_yticks([])
    if save_path:
        plt.savefig(save_path)
    plt.show()


def visualize_search_video(file_path, info, solution=None, save_path=None, fps=30, step_stride=1):
    if isinstance(file_path, np.ndarray):
        array = file_path
    else:
        array = np.loadtxt(file_path, dtype=int)

    expanded_states = info.get("expanded_states", []) if info else []
    if step_stride > 1:
        expanded_states = expanded_states[::step_stride]

    explored_xy = [(c, r) for (r, c) in expanded_states]

    fig, ax = plt.subplots(figsize=(10, 10))
    fig.patch.set_edgecolor('white')
    fig.patch.set_linewidth(0)

    ax.imshow(array, cmap=plt.cm.binary, interpolation='nearest')

    ax.scatter(0, 0, color='green', s=100, label='Start')
    ax.scatter(array.shape[1]-1, array.shape[0]-1, color='blue', s=100, label='End')

    explored_scatter = ax.scatter([], [], color='orange', s=10, alpha=0.6, label='Explored')
    solution_line, = ax.plot([], [], color='red', linewidth=2, label='Solution')

    ax.legend(loc='upper right')
    ax.set_xticks([])
    ax.set_yticks([])

    if solution is not None:
        if not isinstance(solution, np.ndarray):
            solution = np.array(solution)
        solution_xy = solution
    else:
        solution_xy = None

    total_frames = max(len(explored_xy), 1)

    def init():
        explored_scatter.set_offsets(np.empty((0, 2)))
        solution_line.set_data([], [])
        return explored_scatter, solution_line

    def update(frame_idx):
        if explored_xy:
            current = explored_xy[:frame_idx + 1]
            explored_scatter.set_offsets(current)
        if solution_xy is not None and frame_idx >= total_frames - 1:
            solution_line.set_data(solution_xy[:, 0], solution_xy[:, 1])
        return explored_scatter, solution_line

    anim = animation.FuncAnimation(
        fig,
        update,
        init_func=init,
        frames=total_frames,
        interval=1000 / fps,
        blit=True,
    )

    if save_path:
        ext = os.path.splitext(save_path)[1].lower()
        if ext == ".gif":
            writer = animation.PillowWriter(fps=fps)
        else:
            writer = animation.FFMpegWriter(fps=fps)
        anim.save(save_path, writer=writer)
    else:
        plt.show()

def actions_to_path(problem, actions):
    state = problem.initial_state
    path = [state]

    for action in actions:
        state = problem.result(state, action)
        path.append(state)

    # Convert (row, col) → (x, y) for plotting
    return [(c, r) for (r, c) in path]


class MazeProblem(Problem):
    def __init__(self, maze_array, initial_state=(0, 0), goal_state=None):
        self.maze = maze_array
        goal_state = goal_state if goal_state is not None else (self.maze.shape[0]-1, self.maze.shape[1]-1) # Default, End at bottom-right corner

        super().__init__(initial_state, goal_state)
    
    def actions(self, state):
        """
        Returns the list of valid actions (up, down, left, right) from the given state.
        """
        actions = []
        x, y = state
        if x > 0 and self.maze[x-1, y] == 0: # Up
            actions.append('UP')
        if x < self.maze.shape[0]-1 and self.maze[x+1, y] == 0: # Down
            actions.append('DOWN')
        if y > 0 and self.maze[x, y-1] == 0: # Left
            actions.append('LEFT')
        if y < self.maze.shape[1]-1 and self.maze[x, y+1] == 0: # Right
            actions.append('RIGHT')

        return actions
    
    def result(self, state, action):
        """
        Returns the resulting state after executing the given action in the given state.
        """
        x, y = state

        if action == 'UP':
            return (x-1, y)
        elif action == 'DOWN':
            return (x+1, y)
        elif action == 'LEFT':
            return (x, y-1)
        elif action == 'RIGHT':
            return (x, y+1)
        
        raise ValueError(f"Invalid action: {action}")
    
    def step_cost(self, current_state, action, next_state):
        return 1 # Uniform cost for every step


if __name__ == "__main__":
    # install_maze_dataset()

    # Visualize maze
    maze_path = "./datasets/mexwell/maze-dataset/versions/2/imperfect_maze/maze0_dim52.txt"
    visualize_maze(maze_path, solution=None, save_path=None)