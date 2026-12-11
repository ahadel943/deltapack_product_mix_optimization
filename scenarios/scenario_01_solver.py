# ========================================================
# Scenario 01: Increase Raw Material availability by 10%.
# Raw Material increased from 12,000 kg to 13,200 kg.
# ========================================================


import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

# objective function coeffs vector
c = np.array([-4.5, -1.2, -9])

# constraint matrix
A = np.array([
    [0.08, 0.012, 0.25],
    [0.02, 0.006, 0.04],
    [0.012, 0.003, 0.025],
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1]
])

# RHS constraint values vector
scenario_01_b = np.array([13200, 3200, 1800, 80000, 150000, 25000])

# connect each constraint in A to its value in b
scenario_01_constraints = LinearConstraint(A, lb = -np.inf, ub = scenario_01_b)

# decision variables lower and upper bounds
scenario_01_bounds = Bounds(lb = np.zeros(3), ub = np.full(3, np.inf))

# decision variables integrality constraint makes sure that they are whole number
integrality = np.ones(3, dtype = int)

# solver construct
solver = milp(
    c = c,
    integrality = integrality,
    bounds = scenario_01_bounds,
    constraints = scenario_01_constraints
)

if solver.success:
    production = solver.x
    max_contribution = -solver.fun

    print("Optimal Production Plan")
    print("-----------------------")

    print(f"Food Containers: {production[0]:,.0f} pieces")
    print(f"Bottle Caps:     {production[1]:,.0f} pieces")
    print(f"Storage Boxes:   {production[2]:,.0f} pieces")

    print("-----------------------")
    print(f"Maximum Contribution Margin: {max_contribution:,.2f} EGP")

    # resource utilization analysis
    resource_usage = A[:3] @ production

    resource_names = [
        "Raw Material",
        "Labor",
        "Machines"
    ]

    available = scenario_01_b[:3]

    for i in range(3):

        remaining = available[i] - resource_usage[i]

        utilization = (resource_usage[i] / available[i]) * 100

        print(f"\n{resource_names[i]}")
        print(f"Used: {resource_usage[i]:,.2f}")
        print(f"Available: {available[i]:,.2f}")
        print(f"Remaining: {remaining:,.2f}")
        print(f"Utilization: {utilization:.2f}%")
else:
    print("Solver failed:", solver.message)