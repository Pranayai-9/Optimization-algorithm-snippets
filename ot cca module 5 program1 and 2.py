import numpy as np
from ortools.linear_solver import pywraplp

# =============================================================================
# MODULE V: GAME THEORY (SEPARATE IMPLEMENTATIONS)
# =============================================================================

def program_9_solving_2x2_game_lpp():
    """
    Program 9: Solving 2×2 Game using Linear Programming
    Formulate a two-player zero-sum game as an LPP and determine optimal 
    mixed strategies for Player 1 (Row Player) using OR-Tools.
    """
    print("\n=======================================================")
    print("--- Program 9: Solving 2×2 Game using LPP Solver ---")
    print("=======================================================")
    
    # Standard 2x2 Payoff Matrix for Player 1 (Row Player)
    # Row choices: Strategy 1, Strategy 2
    # Column choices: Strategy 1, Strategy 2
    payoff_matrix = [
        [3, -1],
        [-2, 2]
    ]
    
    print("Initial 2x2 Payoff Matrix:")
    for row in payoff_matrix:
        print(f"  {row}")
        
    # Shifting the matrix values to eliminate negative numbers for the solver.
    # This ensures our expected value variable 'v' remains positive.
    min_val = min(min(row) for row in payoff_matrix)
    shift = abs(min_val) + 1 if min_val <= 0 else 0
    shifted_matrix = [[cell + shift for cell in row] for row in payoff_matrix]
    
    # Initialize the Linear Programming GLOP solver
    solver = pywraplp.Solver.CreateSolver('GLOP')
    if not solver:
        print("GLOP Solver not found.")
        return

    # Decision Variables: Probabilities of choosing Row 1 (p1) and Row 2 (p2)
    p1 = solver.NumVar(0.0, 1.0, 'p1')
    p2 = solver.NumVar(0.0, 1.0, 'p2')
    
    # Value of the game (Expected utility to maximize)
    v = solver.NumVar(0.0, solver.infinity(), 'v')

    # Constraint 1: Total probability must equal 100%
    solver.Add(p1 + p2 == 1.0, 'Probability_Unity')

    # Constraints 2 & 3: Expected payoff against Column Player's Strategy 1 and 2
    solver.Add(shifted_matrix[0][0] * p1 + shifted_matrix[1][0] * p2 >= v, 'Against_Col_Strat_1')
    solver.Add(shifted_matrix[0][1] * p1 + shifted_matrix[1][1] * p2 >= v, 'Against_Col_Strat_2')

    # Objective: Maximize the minimum expected payoff (v)
    solver.Maximize(v)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Subtracting the original shift to get the real game value
        actual_game_value = v.solution_value() - shift
        print("\n--- Optimal Solution Found ---")
        print(f"Value of the Game: {actual_game_value:.4f}")
        print("Optimal Mixed Strategy for Row Player:")
        print(f"  Probability of Strategy 1 (p1): {p1.solution_value():.4f}")
        print(f"  Probability of Strategy 2 (p2): {p2.solution_value():.4f}")
    else:
        print("Solver was unable to find an optimal strategy configuration.")
if __name__ == '__main__':
    program_9_solving_2x2_game_lpp() 