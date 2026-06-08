import numpy as np
import matplotlib.pyplot as plt
from ortools.linear_solver import pywraplp
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp
def program_7_assignment_problem():
    """
    Program 7: Assignment Problem using Optimization Solver [cite: 20, 21]
    """
    print("\n--- Program 7: Assignment Problem using Optimization Solver ---")
    cost_matrix = [
        [1, 3, 7],
        [6, 4, 3],
        [5, 8, 1]
    ]
    num_workers = len(cost_matrix)
    num_tasks = len(cost_matrix[0])

    solver = pywraplp.Solver.CreateSolver('CBC')
    if not solver:
        print("SCIP/CBC Solver unavailable.")
        return
    
    x = {}
    for i in range(num_workers):
        for j in range(num_tasks):
            x[i, j] = solver.IntVar(0, 1, f'x_{i}_{j}')

    for i in range(num_workers):
        solver.Add(solver.Sum([x[i, j] for j in range(num_tasks)]) == 1)

    for j in range(num_tasks):
        solver.Add(solver.Sum([x[i, j] for i in range(num_workers)]) == 1)

    objective_terms = [cost_matrix[i][j] * x[i, j] for i in range(num_workers) for j in range(num_tasks)]
    solver.Minimize(solver.Sum(objective_terms))

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f'Total Assignment Cost = {solver.Objective().Value()}')
        for i in range(num_workers):
            for j in range(num_tasks):
                if x[i, j].solution_value() > 0.5:
                    print(f'  Worker {i} assigned to Task {j} (Cost: {cost_matrix[i][j]})')
program_7_assignment_problem()