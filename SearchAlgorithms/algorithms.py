"""
Implementations of various search algorithms.
"""

# Imports
from collections import deque
import heapq
import itertools
from planning_utils import Node, child_node


def _init_info():
    return {
        "expanded_states": [],
        "status": None,
    }

# ==============================================
# Breadth-first search
# ==============================================

# Tree

def bfs_tree(problem):
    """
    Pseudocode:

    function BREADTH-FIRST-SEARCH-TREE(problem) returns a solution, or failure

        node ← a node with STATE = problem.INITIAL-STATE, PATH-COST = 0
        if problem.GOAL-TEST(node.STATE) then return SOLUTION(node)
        frontier ← a FIFO queue with node as the only element
        loop do
            if EMPTY?(frontier) then return failure
            node ← POP(frontier) /* chooses the shallowest node in frontier */
        for each action in problem.ACTIONS(node.STATE) do
            child ← CHILD-NODE(problem, node, action)
            if problem.GOAL-TEST(child.STATE) then return SOLUTION(child)
            frontier ← INSERT(child, frontier)
    """

    info = _init_info()

    # Initialize the root node
    node = Node(problem.initial_state)

    # Check if the initial state is the goal
    if problem.goal_test(node.state):
        info["expanded_states"].append(node.state)
        info["status"] = "ok"
        return node.solution(), info # Return the sequence of actions

    # Initialize the frontier with the root node (FIFO queue)
    frontier = deque([node]) # BFS uses FIFO queue; append to right, pop from left

    while frontier: # Search until no more frontiers
        node = frontier.popleft() # Pop the shallowest node
        info["expanded_states"].append(node.state)

        for action in problem.actions(node.state):
            child = child_node(problem, node, action)

            if problem.goal_test(child.state):
                info["status"] = "ok"
                return child.solution(), info # Return the sequence of actions
            frontier.append(child) # Add child to the end of the queue

    info["status"] = "failure"
    return None, info # If we exhaust the frontier without finding a solution, return failure (None)

# Graph

def bfs_graph(problem):
    """
    Pseudocode:

    function BREADTH-FIRST-SEARCH-GRAPH(problem) returns a solution, or failure

        node ← a node with STATE = problem.INITIAL-STATE, PATH-COST = 0
        if problem.GOAL-TEST(node.STATE) then return SOLUTION(node)
        frontier ← a FIFO queue with node as the only element
        explored ← an empty set
        loop do
            if EMPTY?(frontier) then return failure
            node ← POP(frontier) /* chooses the shallowest node in frontier */
            add node.STATE to explored /* do not expand a previously explored state */

        for each action in problem.ACTIONS(node.STATE) do
            child ← CHILD-NODE(problem, node, action)
            if child.STATE is not in explored or frontier then
            if problem.GOAL-TEST(child.STATE) then return SOLUTION(child)
            frontier ← INSERT(child, frontier)
    """

    info = _init_info()

    # Initialize the root node
    node = Node(problem.initial_state)

    # Check if the initial state is the goal
    if problem.goal_test(node.state):
        info["expanded_states"].append(node.state)
        info["status"] = "ok"
        return node.solution(), info # Return the sequence of actions

    # Initialize the frontier with the root node (FIFO queue)
    frontier = deque([node]) # BFS uses FIFO queue; append to right, pop from left
    explored = set() # Initialize the explored set

    while frontier: # Search until no more frontiers
        node = frontier.popleft() # Pop the shallowest node
        info["expanded_states"].append(node.state)
        explored.add(node.state) # Mark this state as explored

        for action in problem.actions(node.state):
            child = child_node(problem, node, action)

            if child.state not in explored and all(frontier_node.state != child.state for frontier_node in frontier):
                if problem.goal_test(child.state):
                    info["status"] = "ok"
                    return child.solution(), info # Return the sequence of actions
                frontier.append(child) # Add child to the end of the queue

    info["status"] = "failure"
    return None, info # If we exhaust the frontier without finding a solution, return failure (None)

# ==============================================
# Depth-first search
# ==============================================

# Tree
def dfs_tree(problem):
    """
    function DEPTH-FIRST-SEARCH TREE(problem) returns a solution, or failure

        node ← a node with STATE = problem.INITIAL-STATE
        frontier ← a LIFO stack with node as the only element

        loop do
            if EMPTY?(frontier) then return failure

            node ← POP(frontier) /* chooses the deepest node */

            if problem.GOAL-TEST(node.STATE) then return SOLUTION(node)


            for each action in problem.ACTIONS(node.STATE) do
                child ← CHILD-NODE(problem, node, action)

                frontier ← INSERT(child, frontier)

    """
    info = _init_info()

    # Initialize the root node
    node = Node(problem.initial_state)

    # Check if the initial state is the goal
    if problem.goal_test(node.state):
        info["expanded_states"].append(node.state)
        info["status"] = "ok"
        return node.solution(), info # Return the sequence of actions

    # Initialize the frontier with the root node (LIFO stack)
    frontier = [node] # DFS uses LIFO stack; append to end, pop from end

    while frontier: # Search until no more frontiers
        node = frontier.pop() # Pop the deepest node
        info["expanded_states"].append(node.state)

        for action in problem.actions(node.state):
            child = child_node(problem, node, action)
            if problem.goal_test(child.state):
                info["status"] = "ok"
                return child.solution(), info # Return the sequence of actions
            frontier.append(child) # Add child to the end of the stack

    info["status"] = "failure"
    return None, info # If we exhaust the frontier without finding a solution, return failure (None)

# Graph

def dfs_graph(problem):
    """
    function DEPTH-FIRST-SEARCH GRAPH(problem) returns a solution, or failure

        node ← a node with STATE = problem.INITIAL-STATE
        frontier ← a LIFO stack with node as the only element
        explored ← an empty set

        loop do
            if EMPTY?(frontier) then return failure

            node ← POP(frontier) /* chooses the deepest node */

            if problem.GOAL-TEST(node.STATE) then return SOLUTION(node)

            add node.STATE to explored

            for each action in problem.ACTIONS(node.STATE) do
                child ← CHILD-NODE(problem, node, action)

                if child.STATE is not in explored or frontier then
                    frontier ← INSERT(child, frontier)

    """
    info = _init_info()

    # Initialize the root node
    node = Node(problem.initial_state)

    # Check if the initial state is the goal
    if problem.goal_test(node.state):
        info["expanded_states"].append(node.state)
        info["status"] = "ok"
        return node.solution(), info # Return the sequence of actions

    # Initialize the frontier with the root node (LIFO stack)
    frontier = [node] # DFS uses LIFO stack; append to end, pop from end
    explored = set() # Initialize the explored set

    while frontier: # Search until no more frontiers
        node = frontier.pop() # Pop the deepest node
        info["expanded_states"].append(node.state)
        explored.add(node.state) # Mark this state as explored

        for action in problem.actions(node.state):
            child = child_node(problem, node, action)

            if child.state not in explored and all(frontier_node.state != child.state for frontier_node in frontier):
                if problem.goal_test(child.state):
                    info["status"] = "ok"
                    return child.solution(), info # Return the sequence of actions
                frontier.append(child) # Add child to the end of the stack

    info["status"] = "failure"
    return None, info # If we exhaust the frontier without finding a solution, return failure (None)



def ucs_graph(problem):
    """
    function UNIFORM-COST-SEARCH (problem) returns a solution, or failure

        node ← a node with STATE = problem.INITIAL-STATE, PATH-COST = 0
        frontier ← a priority queue ordered by PATH -COST, with node as the only element
        explored ← an empty set
        loop do
        if EMPTY ?( frontier ) then return failure
        node ← POP( frontier ) /* chooses the lowest-cost node in frontier */
        if problem.GOAL-TEST(node.STATE) then return SOLUTION (node)
        add node.STATE to explored
        for each action in problem.ACTIONS(node.STATE) do
        child ← CHILD-NODE( problem, node, action)
        if child.STATE is not in explored or frontier then
        frontier ← INSERT(child , frontier )
        else if child.STATE is in frontier with higher PATH-COST then
        replace that frontier node with child
    """
    info = _init_info()

    # Initialize root node
    node = Node(problem.initial_state, path_cost=0)

    # frontier
    frontier = []
    counter = itertools.count() # Unique sequence count for tie-breaking in heap
    heapq.heappush(frontier, (node.path_cost, next(counter), node)) # Priority queue ordered by path cost

    explored = set() # Explored set

    while frontier:
        _, _, node = heapq.heappop(frontier) # Pop the lowest-cost node
        info["expanded_states"].append(node.state)

        if problem.goal_test(node.state):
            info["status"] = "ok"
            return node.solution(), info # Return the sequence of actions

        explored.add(node.state) # Mark this state as explored

        # expand the node
        for action in problem.actions(node.state):
            child = child_node(problem, node, action)
            child.path_cost = node.path_cost + problem.step_cost(node.state, action, child.state)

            # If child state is not explored and not in frontier, add to frontier
            if child.state not in explored and all(frontier_node[2].state != child.state for frontier_node in frontier):
                heapq.heappush(frontier, (child.path_cost, next(counter), child)) # Add child to frontier
            # If child state is in frontier with higher path cost, replace it
            elif any(frontier_node[2].state == child.state and frontier_node[0] > child.path_cost for frontier_node in frontier):
                # Replace existing node in frontier with higher path cost
                frontier = [(cost, count, n) if n.state != child.state else (child.path_cost, next(counter), child) for cost, count, n in frontier]
                heapq.heapify(frontier) # Re-heapify after modification

    info["status"] = "failure"
    return None, info # If we exhaust the frontier without finding a solution, return failure (None)



def dls_rec(problem, limit):
    """
    function DEPTH-LIMITED-SEARCH(problem, limit) returns a solution, or failure/cutoff
        return RECURSIVE-DLS(MAKE-NODE(problem.INITIAL-STATE), problem, limit)

    function RECURSIVE-DLS(node, problem, limit) returns a solution, or failure/cutoff
        if problem.GOAL-TEST(node.STATE) then return SOLUTION(node)
        else if limit = 0 then return cutoff
        else
        cutoff occurred? ← false
        for each action in problem.ACTIONS(node.STATE) do
        child ← CHILD-NODE(problem, node, action)
        result ← RECURSIVE-DLS(child , problem, limit - 1)
        if result = cutoﬀ then cutoﬀ occurred ? ← true
        else if result != failure then return result
        if cutoﬀ occurred ? then return cutoﬀ else return failure
    """
    info = _init_info()

    def recursive_dls(node, problem, limit):
        info["expanded_states"].append(node.state)
        if problem.goal_test(node.state):
            return node.solution()

        elif limit == 0:
            return 'cutoff'

        else:
            cutoff_occurred = False

            for action in problem.actions(node.state):
                child = child_node(problem, node, action)
                result = recursive_dls(child, problem, limit - 1)

                if result == 'cutoff':
                    cutoff_occurred = True
                elif result != 'failure':
                    return result

            return 'cutoff' if cutoff_occurred else 'failure'

    # Initialize the root node and start recursive search
    node = Node(problem.initial_state)
    result = recursive_dls(node, problem, limit)
    if result == "cutoff":
        info["status"] = "cutoff"
    elif result == "failure":
        info["status"] = "failure"
    else:
        info["status"] = "ok"
    return result, info

def iddfs(problem):
    """
    function ITERATIVE-DEEPENING-SEARCH( problem) returns a solution, or failure

        for depth = 0 to ∞ do
        result ← DEPTH-LIMITED-SEARCH( problem, depth)
        if result != cutoff then return result
    """
    info = {
        "expanded_states": [],
        "iterations": [],
        "status": None,
    }

    depth = 0
    while True:
        result, iter_info = dls_rec(problem, limit=depth)
        iter_info["limit"] = depth
        info["iterations"].append(iter_info)
        info["expanded_states"].extend(iter_info.get("expanded_states", []))
        if result != 'cutoff':
            if result == "failure":
                info["status"] = "failure"
            else:
                info["status"] = "ok"
            return result, info
        depth += 1

def bi_search(problem):
    """
    function BIDIRECTIONAL-SEARCH(problem) returns a solution, or failure
    
        node ← a node with STATE = problem.INITIAL-STATE
        frontier ← a FIFO queue with node as the only element
        explored ← an empty set

        node2 ← a node with STATE = problem.GOAL-STATE
        frontier2 ← a FIFO queue with node2 as the only element
        explored2 ← an empty set

        loop do
            if EMPTY?(frontier) or EMPTY?(frontier2) then return failure

            node ← POP(frontier) /* chooses the shallowest node in frontier */
            add node.STATE to explored

            for each action in problem.ACTIONS(node.STATE) do
                child ← CHILD-NODE(problem, node, action)

                if child.STATE is not in explored or frontier then
                    if child.STATE is in explored2 then return SOLUTION(child) + SOLUTION(node2 corresponding to child.STATE)
                    frontier ← INSERT(child, frontier)

            node2 ← POP(frontier2) /* chooses the shallowest node in frontier2 */
            add node2.STATE to explored2

            for each action in problem.ACTIONS(node2.STATE) do
                child ← CHILD-NODE(problem, node2, action)

                if child.STATE is not in explored2 or frontier2 then
                    if child.STATE is in explored then return SOLUTION(child) + SOLUTION(node corresponding to child.STATE)
                    frontier2 ← INSERT(child, frontier2)
    """
    pass # Not implemented yet; can be complex to implement correctly