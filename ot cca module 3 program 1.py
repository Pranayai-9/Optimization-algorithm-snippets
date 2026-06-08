import numpy as np
import matplotlib.pyplot as plt
from ortools.linear_solver import pywraplp
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp
def program_5_transportation_optimization():
    """
    Program 5: Transportation Cost Optimization [cite: 15, 16]
    """
    print("\n--- Program 5: Transportation Cost Optimization ---")
    solver = pywraplp.Solver.CreateSolver('GLOP')
    if not solver:
        return
    
    costs = [[22, 30, 10], [5, 4, 8]]
    supply = [20, 30]
    demand = [10, 25, 15]
    
    num_sources = len(supply)
    num_destinations = len(demand)
    
    x = {}
    for i in range(num_sources):
        for j in range(num_destinations):
            x[i, j] = solver.NumVar(0, solver.infinity(), f'x_{i}_{j}')
            
    for i in range(num_sources):
        solver.Add(solver.Sum([x[i, j] for j in range(num_destinations)]) <= supply[i])
        
    for j in range(num_destinations):
        solver.Add(solver.Sum([x[i, j] for i in range(num_sources)]) >= demand[j])
        
    objective_terms = [costs[i][j] * x[i, j] for i in range(num_sources) for j in range(num_destinations)]
    solver.Minimize(solver.Sum(objective_terms))
    
    status = solver.Solve()
    
    if status == pywraplp.Solver.OPTIMAL:
        print(f"Minimum Transportation Cost = {solver.Objective().Value()}")
        for i in range(num_sources):
            for j in range(num_destinations):
                if x[i, j].solution_value() > 0:
                    print(f"  Ship {x[i, j].solution_value()} units from Source {i} -> Destination {j}")
program_5_transportation_optimization()