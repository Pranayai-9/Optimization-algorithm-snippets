import numpy as np
import matplotlib.pyplot as plt
from ortools.linear_solver import pywraplp
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp



def program_1_graphical_lpp():
    """
    Program 1: Graphical Interpretation of LPP [cite: 5, 6]
    Maximize Z = 3x + 5y
    Subject to:
    x + 2y <= 8
    3x + 2y <= 12
    x, y >= 0
    """
    print("\n==================================================")
    print("--- Program 1: Graphical Interpretation of LPP ---")
    print("==================================================")
    
    x_vals = np.linspace(0, 10, 400)
    y_vals = np.linspace(0, 10, 400)
    X, Y = np.meshgrid(x_vals, y_vals)
    
    constraint1 = (X + 2*Y <= 8)
    constraint2 = (3*X + 2*Y <= 12)
    non_negative_x = (X >= 0)
    non_negative_y = (Y >= 0)
    
    feasible_region = constraint1 & constraint2 & non_negative_x & non_negative_y
    
    plt.figure(figsize=(8, 8))
    plt.plot(x_vals, (8 - x_vals) / 2, label=r'$x + 2y \leq 8$', color='blue')
    plt.plot(x_vals, (12 - 3*x_vals) / 2, label=r'$3x + 2y \leq 12$', color='orange')
    
    plt.imshow(feasible_region.astype(int), extent=(0, 10, 0, 10), origin='lower', alpha=0.2, cmap='Greens')
    
    corners = [(0, 0), (4, 0), (0, 4), (2, 3)]
    best_z = -1
    optimal_point = (0, 0)
    
    for pt in corners:
        z = 3 * pt[0] + 5 * pt[1]
        if z > best_z:
            best_z = z
            optimal_point = pt
        plt.plot(pt[0], pt[1], 'ro')
        plt.text(pt[0] + 0.1, pt[1] + 0.1, f'{pt} Z={z}')
        
    plt.plot(optimal_point[0], optimal_point[1], '*', markersize=15, color='gold', label='Optimal Solution')
    
    plt.xlim(0, 6)
    plt.ylim(0, 6)
    plt.xlabel('Variable X')
    plt.ylabel('Variable Y')
    plt.title(f'Graphical LPP Solution (Max Z = {best_z} at {optimal_point})')
    plt.legend()
    plt.grid(True)
    print("Displaying plot window... Close the window to proceed to the next program.")
    plt.show(block=True)  # Forces the plot window to stay open and pause execution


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
        print(f'Objective value (Max Z) = {solver.Objective().Value()}')
        print(f'x = {x.solution_value()}')
        print(f'y = {y.solution_value()}')
    else:
        print('The problem does not have an optimal solution.')
print("Initializing Continuous Comprehensive Assessment (CCA-1) Run...")
program_1_graphical_lpp()
