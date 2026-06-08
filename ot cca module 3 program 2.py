import numpy as np
import matplotlib.pyplot as plt
from ortools.linear_solver import pywraplp
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp
def program_6_unbalanced_transportation():
    """
    Program 6: Handling Unbalanced Transportation Problems [cite: 17, 18]
    """
    print("\n--- Program 6: Handling Unbalanced Transportation Problems ---")
    
    supply = [20, 30]
    demand = [10, 15, 5]
    costs = [[2, 3, 1], [5, 4, 8]]
    
    total_supply = sum(supply)
    total_demand = sum(demand)
    
    print(f"Initial Total Supply: {total_supply}, Initial Total Demand: {total_demand}")
    
    if total_supply > total_demand:
        print("Adding Dummy Destination to balance demand deficit...")
        dummy_demand = total_supply - total_demand
        demand.append(dummy_demand)
        for row in costs:
            row.append(0)
    elif total_demand > total_supply:
        print("Adding Dummy Source to balance supply deficit...")
        dummy_supply = total_demand - total_supply
        supply.append(dummy_supply)
        costs.append([0] * len(demand))

    solver = pywraplp.Solver.CreateSolver('GLOP')
    num_sources = len(supply)
    num_destinations = len(demand)
    
    x = {}
    for i in range(num_sources):
        for j in range(num_destinations):
            x[i, j] = solver.NumVar(0, solver.infinity(), f'x_{i}_{j}')
            
    for i in range(num_sources):
        solver.Add(solver.Sum([x[i, j] for j in range(num_destinations)]) == supply[i])
    for j in range(num_destinations):
        solver.Add(solver.Sum([x[i, j] for i in range(num_sources)]) == demand[j])
        
    objective_terms = [costs[i][j] * x[i, j] for i in range(num_sources) for j in range(num_destinations)]
    solver.Minimize(solver.Sum(objective_terms))
    
    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        print(f"Optimal Cost (Balanced with Dummy Framework) = {solver.Objective().Value()}")
        for i in range(num_sources):
            for j in range(num_destinations):
                if x[i, j].solution_value() > 0:
                    print(f"  Source {i} Allocation to Destination {j} = {x[i, j].solution_value()}")

program_6_unbalanced_transportation()
