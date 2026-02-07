# Table of Contents

- [Table of Contents](#table-of-contents)
- [TODO](#todo)
- [Objective](#objective)
- [Maze Environments](#maze-environments)
  - [Perfect Mazes](#perfect-mazes)
  - [Imperfect Mazes](#imperfect-mazes)
- [Goal-Based Agents](#goal-based-agents)
  - [Goal Formulation](#goal-formulation)
- [Problem Formulation](#problem-formulation)
- [Search for Solutions](#search-for-solutions)
- [Graph Search and Repeated States](#graph-search-and-repeated-states)
- [Nodes vs. States](#nodes-vs-states)
- [Data Structures](#data-structures)
- [Measuring Search Performance](#measuring-search-performance)
- [Search Algorithms](#search-algorithms)
- [Uninformed Search](#uninformed-search)
  - [Breadth-first-search](#breadth-first-search)
  - [Uniform-cost search](#uniform-cost-search)
  - [Depth-first search](#depth-first-search)
  - [Depth-limited search](#depth-limited-search)
  - [Iterative deepening depth-first search](#iterative-deepening-depth-first-search)
  - [Bidirectional search](#bidirectional-search)
- [Reference](#reference)

# TODO

- Implement and evaluate BFS, DFS (graph and tree versions)
- Implement other uninformed variants properly - ucs, backtracking, dls, iddfs, ils, bider
- Theory and implement informed search methods.

# Objective

The objective of this experiment is to gain hands-on experience implementing and analyzing classical search algorithms in toy robot navigation tasks using point-maze environments. The primary goal is to understand how to **formally define a planning problem**, implement appropriate **solution methods**, and perform a **systematic analysis** of search behavior.

# Maze Environments

Labyrinths and mazes differ fundamentally in structure:

* **Labyrinths** contain a single path with no choices or dead ends.
* **Mazes** contain multiple paths, junctions, and dead ends, requiring decision-making during navigation.

We consider two classes of mazes:

## Perfect Mazes

A perfect maze has:

* Exactly one unique path between any two cells
* No loops or cycles
* A structure equivalent to a spanning tree over a grid

## Imperfect Mazes

Imperfect mazes:

* Allow multiple paths between the same locations
* Contain loops and redundant connections
* Introduce cycles into the state space

For all experiments:

* The **entry point** is the upper-left corner of the grid
* The **exit point** is the lower-right corner

# Goal-Based Agents

A **goal-based agent** selects actions based on whether they lead toward a specified goal condition.

## Goal Formulation

In the maze-solving problem, the goal is to reach the exit cell.
The goal test is therefore a simple check of whether the agent’s current state corresponds to the exit location.

# Problem Formulation

Given a goal, we must precisely define the problem to be solved.
In planning terminology, a problem is defined by the following five components:

1. **Initial State**
   The starting position of the agent (upper-left cell).

2. **Actions**
   The set of admissible actions at each state.
   In this grid-based environment, actions correspond to movement in the four cardinal directions (up, down, left, right), subject to boundary conditions and obstacle constraints.

3. **Transition Model**
   A deterministic mapping from a state–action pair to the resulting state.

4. **Goal Test**
   A predicate that determines whether the current state is the goal state (exit cell).

5. **Path Cost**
   A cost function that assigns a numeric cost to a path.
   This can be defined via step costs that depend on the current state, action, and resulting state.

> **Note:** Step costs are assumed to be non-negative, which is required for the optimality guarantees of the search algorithms discussed in this experiment.

The maze navigation task is a simplified (toy) problem that allows us to focus on the mechanics of search without additional real-world complexities.

# Search for Solutions

Finding a solution involves searching for a sequence of actions that transforms the initial state into a goal state.

Enumerating action sequences from the initial state generates a **search tree**:

* Each **node** corresponds to a possible configuration reached during search
* Expanding a node generates child nodes via applicable actions
* The set of generated but unexpanded nodes is called the **frontier** (or open list)

Search proceeds by repeatedly selecting a node from the frontier, expanding it, and adding its children back to the frontier until:

* A goal node is found, or
* The frontier becomes empty (failure)

This process defines a **tree search** algorithm.

# Graph Search and Repeated States

In many environments (especially imperfect mazes), the same state can be reached via different paths, leading to cycles and redundant exploration.

To prevent infinite expansion and unnecessary work, we maintain an **explored set** (or closed list) that records states that have already been expanded. Nodes whose states appear in this set are not expanded again.

This modification converts tree search into **graph search**, which is essential for cyclic state spaces.

# Nodes vs. States

A **node** is a search data structure and should not be confused with a state.

A node consists of:

* The **state**
* A pointer to the **parent node**
* The **action** applied to the parent to generate this node
* The **path cost** from the root to the node

Nodes store additional bookkeeping information required for search, whereas states represent configurations of the environment.

# Data Structures

* The **frontier** is implemented using a queue, stack, or priority queue depending on the search strategy.
* The **explored set** is implemented as a hash table (set) for efficient membership checking.

# Measuring Search Performance

Search algorithms are evaluated using the following criteria:

1. **Completeness**
   Is the algorithm guaranteed to find a solution if one exists?

2. **Optimality**
   Does the algorithm find a solution with minimal path cost?

3. **Time Complexity**
   How long does it take to find a solution in the worst case?

4. **Space Complexity**
   How much memory is required during the search?


# Search Algorithms

Search algorithms can be classified into:

* **Uninformed (Blind) Search**
  Algorithms that use only the problem definition, with no additional guidance.

* **Informed (Heuristic) Search**
  Algorithms that use problem-specific heuristics to guide exploration.

# Uninformed Search

## Breadth-first-search
Breadth-first-search (BFS) is a graph-search algorithm that expands every node at the current level before children nodes at the next level, particularly, the shallowest node is expanded first. This guarantees that any node that satisfies the goal test does infact trace back the shortest path.  

* BFS is complete. Given that a solution exists, for finite branching, the goal node must eventually end up as the shallowest node.
* BFS returns the shallowest goal node which is not necessarily optimal. It is optimal only when the path cost is non-decreasing across depth.
* Suppose every node expands into b branches and the solution is at depth d. Then, the algorithm explores b^k nodes at every level k. Thus, the time complexity of BFS is O($\sum b^k$) = O($b^d$)
* The algorithm tracks explored nodes and new frontiers. In worst case, explored set contains $b^{(d-1)}$ nodes and the frontier contains $b^d$ nodes. Thus, the space complexity is O($b^d$). Exponential time complexity can be forgiven sometimes, but never exponential space complexity. Hence, BFS is only preferred for small instance problems.

> NOTE: The goal test is applied to each node when generated and not when expanded. In BFS, this is sufficient and the latter worsens time complexity to O($b^(d+1)$)

## Uniform-cost search
 
Uniform-cost search (UCS) works similar to BFS but using path costs than depth. Instead of expanding the shallowest node at each level, it expands the node with the least path cost from root. The goal test is applied to nodes on expansion rather than generation to ensure we choose one with least path cost. The frontiers are also updated if any node reappears but with a lower path cost.

* UCS is complete if a solution exists and the cost of every step is positive. This is because zero-cost steps may form infinite cycles of search.
* It is optimal in general. On every expansion, the optimal path till that level is figured.
* The time and space complexity is similar to that of BFS but uses the path cost than the depth. Let C* be the cost of the optimal solution and assume every step cost is atleast e. Then, the worst-case time and space complexity is O($b^{(1 + floor(C* / e))}$). The addition of 1 in the exponent comes from the fact that the goal test is applied on expansion.

> NOTE: UCS simplifies to BFS for constant step-cost problems.

## Depth-first search

Depth-first search (DFS) always expands the deepest node from the frontier. This proceeds until the deepest level from that node which have no successors before proceeding onto the next deepest node.

* DFS implemented as a graph search algorithm is complete in finite state spaces while the tree search version is not complete.
* DFS is non-optimal. Since it searches by depth first, it, in general, may return a goal node with a longer path than a shallower one yet to explore.
* The time complexity is O($b^m$) where m is the maximum depth of the search.
* However, DFS emerges a victor in space complexity. Once a depth search from a node fails, all corresponding frontiers are cleared.The space complexity of DFS is O(bm) for the tree search version. The graph search method does not provide any benefit.

> NOTE: A variant of DFS called **backtracking search** uses even less memory. It only expands one successor at a time and keeps note of the successor function to generate the rest. This enables a space complexity of O(m) only.

## Depth-limited search
DFS may be applied to infinite state spaces given a depth limit (l) after which no successors would be generated (cutoff). This forms the depth-limited search (DLS) algorithm.
* DLS is complete only if d <= l.
* It is non-optimal for l > d.
* Time complexity is O($b^l$).
* Space complexity is O(bl).

## Iterative deepening depth-first search

Iterative deepening depth-first search (IDDFS) is an iterative depth-limited search algorithm that keeps repeating the search by increasing the depth limit and trying again. It may seem wasteful to keep repeating the expansion of the first few levels but it turns out the difference is insignificant.
* It is complete for finite branching.
* It is optimal for non-decreasing step costs across depth.
* Time complexity is O($b^d$).
* Space complexity is O($bd$).

> NOTE: A similar iterative variant for UCS, iterative lengthening search may be implemented but proves to be useless given the step costs may be arbitrary unlike depth of the node in a tree.

## Bidirectional search

The key idea here is to search simultaneously from both the initial and the goal state (given that the problem corresponds to a well-defined set of explicit goal states) and find a solution via intersection of the two frontiers. It is to be noted that the first such intersection found need not trace the shortest path.This can be solved via storing the best in a hash table that adds constant complexity.
* The time complexity and space complexity is reduced greatly from that of unidirectional BFS - O($b^{(d/2)}$).


# Reference

Russell, S. J., & Norvig, P.
**Artificial Intelligence: A Modern Approach**, 3rd Edition
