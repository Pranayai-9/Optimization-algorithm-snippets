import numpy as np
import matplotlib.pyplot as plt
from ortools.linear_solver import pywraplp
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp
def program_2_formulation_lpp():
    """
    Program 2: Formulation and Solution of LPP [cite: 7, 8]
    """
    print("\n--- Program 2: Formulation and Solution of LPP ---")
    solver = pywraplp.Solver.CreateSolver('GLOP')
    if not solver:
        print("Solver GLOP unavailable.")
        return

    x = solver.NumVar(0, solver.infinity(), 'x')
    y = solver.NumVar(0, solver.infinity(), 'y')

    solver.Add(x + 2 * y <= 8, 'Constraint_1')
    solver.Add(3 * x + 2 * y <= 12, 'Constraint_2')
    solver.Maximize(3 * x + 5 * y)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print('Solution Found:')
    # Rounding or formatting to 2 decimal places cleans up floating-point noise
        print(f'Objective value (Max Z) = {solver.Objective().Value():.2f}')
        print(f'x = {round(x.solution_value(), 4)}')
        print(f'y = {round(y.solution_value(), 4)}') 
    else:
        print('The problem does not have an optimal solution.')

program_2_formulation_lpp()