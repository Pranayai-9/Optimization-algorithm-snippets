import numpy as np
import matplotlib.pyplot as plt
from ortools.linear_solver import pywraplp
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp
def program_8_tsp():
    """
    Program 8: Travelling Salesman Problem (TSP) [cite: 22, 23]
    """
    print("\n--- Program 8: Travelling Salesman Problem (TSP) ---")
    distance_matrix = [
        [0, 2451, 713, 1018], 
        [451, 0, 1745, 1524],
        [713, 1745, 0, 355],
        [1018, 1524, 355, 0]
    ]
    
    manager = pywrapcp.RoutingIndexManager(len(distance_matrix), 1, 0)
    routing = pywrapcp.RoutingModel(manager)

    def distance_callback(from_index, to_index):
        return distance_matrix[manager.IndexToNode(from_index)][manager.IndexToNode(to_index)]

    transit_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)

    search_parameters = pywrapcp.DefaultRoutingSearchParameters()
    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC)

    solution = routing.SolveWithParameters(search_parameters)

    if solution:
        print(f"Total Route Distance: {solution.ObjectiveValue()} miles")
        index = routing.Start(0)
        plan_output = 'Route:'
        while not routing.IsEnd(index):
            plan_output += f' {manager.IndexToNode(index)} ->'
            index = solution.Value(routing.NextVar(index))
        plan_output += f' {manager.IndexToNode(index)}'
        print(plan_output)
program_8_tsp()
