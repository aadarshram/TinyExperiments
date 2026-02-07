class Node:
    """
    NODE = (STATE, PARENT, ACTION, PATH-COST, DEPTH)
    """
    def __init__(self, state, parent=None, action=None, path_cost=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.path_cost = path_cost
        self.depth = 0 if parent is None else parent.depth + 1 # Depth is a derived parameter from parent
    
    def solution(self):
        """
        Returns the sequence of actions as solution to reach this node from the root.
        """
        actions = []
        node = self
        while node.parent is not None:
            actions.append(node.action)
            node = node.parent
        return list(reversed(actions))

class Problem:
    def __init__(self, initial_state, goal_state):
        self.initial_state = initial_state
        self.goal_state = goal_state
    
    def actions(self, state):
        """
        Returns the list of actions that can be executed in the given state.
        To be implemented by subclasses.
        """
        raise NotImplementedError

    def result(self, state, action):
        """
        Returns the resulting state after executing the given action in the given state.
        To be implemented by subclasses.
        """
        raise NotImplementedError
    
    def goal_test(self, state):
        """
        Returns True if the given state is a goal state.
        """
        return state == self.goal_state
    
    def step_cost(self, current_state, action, next_state):
        """
        Returns the cost of taking the given action from current_state to next_state.
        Default cost is 1
        """
        return 1
    

def child_node(problem, parent, action):
    """
    Returns the child node resulting from applying the given action to the parent node.
    """
    next_state = problem.result(parent.state, action)
    path_cost = parent.path_cost + problem.step_cost(parent.state, action, next_state)
    return Node(state=next_state, parent=parent, action=action, path_cost=path_cost)