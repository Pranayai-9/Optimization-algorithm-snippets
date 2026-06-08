import numpy as np
import matplotlib.pyplot as plt
from ortools.linear_solver import pywraplp
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp
def program_3_simplex_solver():
    """
    Program 3: Solving LPP using Solver (Simplex Approach) [cite: 10, 11]
    """
    print("\n--- Program 3: Solving LPP using Solver (Simplex Approach) ---")
    solver = pywraplp.Solver.CreateSolver('GLOP')
    if not solver:
        return

    x1 = solver.NumVar(0, solver.infinity(), 'x1')
    x2 = solver.NumVar(0, solver.infinity(), 'x2')

    solver.Add(2 * x1 + x2 <= 10, 'C1')
    solver.Add(x1 + 3 * x2 <= 15, 'C2')
    solver.Maximize(4 * x1 + 3 * x2)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f'Optimal Objective Value = {solver.Objective().Value()}')
        print(f'x1 = {x1.solution_value()}')
        print(f'x2 = {x2.solution_value()}')
        print(f'Iterations: {solver.iterations()}')
    else:
        print('Optimal solution not found.')

program_3_simplex_solver()