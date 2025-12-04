from aima.csp import *
from aima.search import *
from aima.logic import *
# Task01
"""
MyProblem = NQueensProblem(4)
DepthFirstSearch = depth_first_tree_search(MyProblem)
BreadthFirstSearch = breadth_first_tree_search(MyProblem)
AstarSearch = astar_search(MyProblem)
print(DepthFirstSearch.path())
print(BreadthFirstSearch.path())
print(AstarSearch)
"""

# Task02
"""
class StudentProblem(Problem):

    def __init__(self):
        self.initial = (tuple([-1] * 4))
        self.goal = (10, 2, 1, 6)
        Problem.__init__(self, self.initial, self.goal)

    def actions(self, state):
        if state[-1] != -1:
            return []
        else:
            return [action for action in range(1, 11) if action not in state]

    def result(self, state, action):
        index = state.index(-1)
        new = list(state[:])
        new[index] = action
        return tuple(new)


print(depth_first_tree_search(StudentProblem()).path())
"""
neighbours = {'R1': ['R2', 'R3', 'R5', 'R6'],
              'R2': ['R1', 'R3', 'R4', 'R5', 'R6'],
              'R3': ['R1', 'R2', 'R4', 'R6'],
              'R4': ['R3', 'R2'],
              'R5': ['R1', 'R2', 'R6'],
              'R6': ['R1', 'R2', 'R3', 'R5']
              }

Variables = neighbours.keys()
Domain = UniversalDict(['Blue', 'Green', 'White', 'Black'])


def constraint(var1, val1, var2, val2):
    return val1 != val2


CSP_Problem = CSP(Variables, Domain, neighbours, constraint)

print(depth_first_tree_search(CSP_Problem))
