"""
Maze Solver using various search algorithms.
"""
# Imports
import numpy as np
import matplotlib.pyplot as plt
from collections import deque

from maze_utils import MazeProblem, visualize_maze, actions_to_path, visualize_search_video
from algorithms import bfs_tree, bfs_graph, dfs_tree, dfs_graph, dls_rec
from planning_utils import Node, child_node

maze_path = "./datasets/mexwell/maze-dataset/versions/2/perfect_maze/maze0_dim42.txt"
maze = np.loadtxt(maze_path, dtype=int)
algo = "dfs_graph"  # Change to desired algorithm: bfs_tree, bfs_graph, dfs_tree, dfs_graph, dls_rec

# Maze has wall borders; actual entry is (1,0) and exit is (rows-2, cols-1)
problem = MazeProblem(maze, initial_state=(1, 0), goal_state=(maze.shape[0]-2, maze.shape[1]-1))
if algo == "bfs_graph":
    solution, info = bfs_graph(problem)
if algo == "dfs_graph":
    solution, info = dfs_graph(problem)
    
if solution is None or solution == 'cutoff' or solution == 'failure':
    print(f"No solution found. Result: {solution}")
else:
    path = actions_to_path(problem, solution)
    visualize_maze(maze_path, solution=path, save_path=f"./results/{algo}_maze_solution.png")
    visualize_search_video(maze_path, info=info, solution=path, save_path=f"./results/{algo}_maze_search_video.mp4")