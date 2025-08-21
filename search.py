# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util
from game import Directions
from typing import List

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()




def tinyMazeSearch(problem: SearchProblem) -> List[Directions]:
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    "*** YOUR CODE HERE ***"
    # util.raiseNotDefined()
    stack = util.Stack()
    stack.push((problem.getStartState(), []))
    
    # Keep track of visited states to avoid cycles
    visited = set()
    
    while not stack.isEmpty():
        state, path = stack.pop()
        
        # If we've reached the goal, return the path
        if problem.isGoalState(state):
            return path
        
        # If we haven't visited this state before
        if state not in visited:
            visited.add(state)
            
            # Explore all successors
            for successor, action, _ in problem.getSuccessors(state):
                if successor not in visited:
                    # Add to stack with new path
                    stack.push((successor, path + [action]))
    
    # If no solution found
    return []
   
def breadthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    # util.raiseNotDefined()
    queue = util.Queue()
    queue.push((problem.getStartState(), []))
    
    # Keep track of visited states to avoid cycles
    visited = set()
    
    while not queue.isEmpty():
        state, path = queue.pop()
        
        # If we've reached the goal, return the path
        if problem.isGoalState(state):
            return path
        
        # If we haven't visited this state before
        if state not in visited:
            visited.add(state)
            
            # Explore all successors
            for successor, action, _ in problem.getSuccessors(state):
                if successor not in visited:
                    # Add to queue with new path
                    queue.push((successor, path + [action]))
    
    # If no solution found
    return []

def uniformCostSearch(problem: SearchProblem) -> List[Directions]:
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    # util.raiseNotDefined()
    frontier = util.PriorityQueue()
    frontier.push((problem.getStartState(), [], 0), 0)
    
    # Visited dictionary to track the best known cost for each state
    visited = {}
    
    while not frontier.isEmpty():
        state, path, current_cost = frontier.pop()
        
        # Check if we've reached the goal
        if problem.isGoalState(state):
            return path
        
        # Only process if we haven't seen this state or found a cheaper path
        if state not in visited or current_cost < visited[state]:
            visited[state] = current_cost
            
            # Explore all successors
            for successor, action, step_cost in problem.getSuccessors(state):
                new_cost = current_cost + step_cost
                new_path = path + [action]
                frontier.push((successor, new_path, new_cost), new_cost)
    
    return []  # No solution found

def nullHeuristic(state, problem=None) -> float:
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic) -> List[Directions]:
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    frontier = util.PriorityQueue()
    start_state = problem.getStartState()
    frontier.push((start_state, [], 0), 0 + heuristic(start_state, problem))
    
    # Keep track of visited states and their best known cost
    visited = {}
    
    while not frontier.isEmpty():
        state, path, cost_so_far = frontier.pop()
        
        # If we've reached the goal, return the path
        if problem.isGoalState(state):
            return path
        
        # If we haven't visited this state or found a better path to it
        if state not in visited or cost_so_far < visited[state]:
            visited[state] = cost_so_far
            
            # Explore all successors
            for successor, action, step_cost in problem.getSuccessors(state):
                new_cost = cost_so_far + step_cost
                new_path = path + [action]
                priority = new_cost + heuristic(successor, problem)
                frontier.push((successor, new_path, new_cost), priority)
    
    # If no solution found
    return []

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
