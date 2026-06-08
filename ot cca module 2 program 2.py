import numpy as np
import matplotlib.pyplot as plt
from ortools.linear_solver import pywraplp
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp
def program_4_detection_infeasible():
    """
    Program 4: Detection of Infeasible Solutions [cite: 22, 13]
    """
    print("\n--- Program 4: Detection of Infeasible Solutions ---")
    solver = pywraplp.Solver.CreateSolver('GLOP')
    if not solver:
        return

    x = solver.NumVar(0, solver.infinity(), 'x')
    solver.Add(x <= 5, 'C1')
    solver.Add(x <= 15, 'C2')
    solver.Maximize(x)
    
    status = solver.Solve()

    if status == pywraplp.Solver.INFEASIBLE:
        print("Solver Behavior Analysis: The solver successfully detected an INFEASIBLE status due to conflicting constraints.")
    else:
        print(f"Solver ended with status code: {status}")

program_4_detection_infeasible()
