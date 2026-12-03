import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator


X = np.array([[0, 1], [1, 0]])

H = (1 / np.sqrt(2)) * np.array([
    [1, 1],
    [1, -1]
])

zero_state = np.array([1, 0])
plus_state = (1 / np.sqrt(2)) * np.array([1, 1])
minus_state = (1 / np.sqrt(2)) * np.array([1, -1])

result_a = X @ H @ zero_state
result_b = H @ X @ zero_state

print(f"A: {result_a}")
print(f"B: {result_b}")

print(np.allclose(result_a, plus_state))
print(np.allclose(result_b, minus_state))
print(np.allclose(X @ H, H @ X))

"""
Checking the commutative properties of matrices
"""

commutator = X @ H - H @ X      # commutator matrices will give zero output

print(commutator)
print(np.allclose(commutator, np.zeros((2, 2))))

"""
- Operators describe transformations across the entire state space.
- A particular input state only reveals how those transformations act on that one state.
"""

cnot = QuantumCircuit(2)
cnot.cx(0, 1)

swap = QuantumCircuit(2)
swap.swap(0, 1)

U = Operator(cnot).data
V = Operator(swap).data

commutator = U @ V - V @ U

print("Commutator:")
print(commutator)

print("Do they commute?", np.allclose(
    commutator, np.zeros((4, 4))
))

"""
Notice that the first column contains only zeros in commutator. Why?

Because the first computational basis state is |00>, and both CNOT and SWAP leave it unchanged.
Therefore, although the operators don't commute generally, they agree on this particular input.
"""


def compose_operators(first_operator, second_operator):
    return second_operator @ first_operator


XH = compose_operators(H, X)
HX = compose_operators(X, H)

print(np.allclose(XH, X @ H))
print(np.allclose(HX, H @ X))
print(np.allclose(XH, HX))

"""
Summary of the three concepts learnt today:
1. Matrix multiplication is generally non-commutative.
2. A zero commutator means two operators commute.
3. Different operators can produce the same output for a particular input state.
"""
