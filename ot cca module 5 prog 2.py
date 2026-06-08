import numpy as np
from ortools.linear_solver import pywraplp
def program_10_strategy_optimization_game_theory():
    """
    Program 10: Strategy Optimization in Game Theory
    Develop a program to analyze payoff matrices, determine if a pure strategy 
    (Saddle Point) exists, and compute optimal strategies for competitive decisions.
    """
    print("\n=========================================================")
    print("--- Program 10: Strategy Optimization in Game Theory ---")
    print("=========================================================")
    
    # Setting up a competitive 3x3 scenario matrix to showcase scalability
    payoff_matrix = np.array([
        [2, -1, 4],
        [3,  2, 6],
        [0,  1, 3]
    ])
    
    print("Analyzing Competitive Decisions Matrix (3x3):")
    print(payoff_matrix)
    
    num_rows, num_cols = payoff_matrix.shape
    
    # 1. Step: Check for Pure Strategy equilibrium (Saddle Point)
    # A saddle point is simultaneously a minimum in its row and a maximum in its column.
    row_mins = np.min(payoff_matrix, axis=1)
    col_maxs = np.max(payoff_matrix, axis=0)
    
    maximin = np.max(row_mins)
    minimax = np.min(col_maxs)
    
    print(f"\nAnalysis Metrics:")
    print(f"  Row Minimums (Maximin search space): {row_mins} -> Maximin value = {maximin}")
    print(f"  Column Maximums (Minimax search space): {col_maxs} -> Minimax value = {minimax}")
    
    if maximin == minimax:
        print("\nResult: Pure Strategy (Saddle Point) Detected!")
        # Find index locations of the saddle point
        saddle_points = [(r, c) for r in range(num_rows) for c in range(num_cols) 
                         if payoff_matrix[r, c] == maximin]
        for r, c in saddle_points:
            print(f"  Optimal Pure Strategy Point at: Row {r}, Column {c} (Value: {payoff_matrix[r, c]})")
        return
        
    print("\nResult: No Saddle Point exists. Proceeding to Mixed Strategy Optimization...")
    
    # 2. Step: Mixed Strategy LP Framework for any sized matrix 
    shift = abs(np.min(payoff_matrix)) + 1 if np.min(payoff_matrix) <= 0 else 0
    shifted_matrix = payoff_matrix + shift
    
    solver = pywraplp.Solver.CreateSolver('GLOP')
    if not solver:
        return
        
    # Dynamic generation of probability decision variables based on row count
    p_vars = [solver.NumVar(0.0, 1.0, f'p_{i}') for i in range(num_rows)]
    v = solver.NumVar(0.0, solver.infinity(), 'v')
    
    # Constraint: Sum of all Row probabilities must equal 1
    solver.Add(solver.Sum(p_vars) == 1.0)
    
    # Dynamic constraint generation mapping row strategies against column conditions
    for col in range(num_cols):
        solver.Add(solver.Sum(shifted_matrix[row, col] * p_vars[row] for row in range(num_rows)) >= v)
        
    solver.Maximize(v)
    status = solver.Solve()
    
    if status == pywraplp.Solver.OPTIMAL:
        optimized_value = v.solution_value() - shift
        print("\n--- Optimized Decision Strategy ---")
        print(f"Expected Game Value: {optimized_value:.4f}")
        print("Optimal Allocation Vectors for Competitive Edge:")
        for idx, var in enumerate(p_vars):
            print(f"  Row Strategy {idx} Allocation: {var.solution_value():.4f}")
    else:
        print("Strategy optimization failed.")
if __name__ == '__main__':
    program_10_strategy_optimization_game_theory()