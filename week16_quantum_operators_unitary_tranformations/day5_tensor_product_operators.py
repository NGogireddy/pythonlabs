import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from day3_unitary_validation import is_unitary


I = np.array([
    [1, 0],
    [0, 1]
])

X = np.array([
    [0, 1],
    [1, 0]
])

operator_q0 = np.kron(I, X)
operator_q1 = np.kron(X, I)

print("Operator acting on q0:")
print(operator_q0)

print("Operator acting on q1:")
print(operator_q1)

zero_state = np.array([1, 0, 0, 0])

print(operator_q0 @ operator_q1 @ zero_state)
print(operator_q1 @ operator_q0 @ zero_state)

qc = QuantumCircuit(2)
qc.x(0)

qiskit_operator = Operator(qc)

print(qiskit_operator.data)
print(np.allclose(operator_q0, qiskit_operator.data))

qc = QuantumCircuit(2)
qc.cx(0, 1)

cnot_manual = np.array([
    [1, 0, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 1, 0],
    [0, 1, 0, 0]
])
cnot_operator = Operator(qc)

print(cnot_operator.data)
print(np.allclose(cnot_manual, cnot_operator.data))
print("Is CNOT unitary?", is_unitary(cnot_manual))

"""
Learning. 
1. Tensor products: Used np.kron() to construct 4×4 operators from 2×2 single-qubit operators.
2. Qubit ordering: Confirmed that \(I\otimes X\) operates on q0, while \(X\otimes I\) operates on q1.
3. Commutativity: Verified that operators acting on separate qubits commute in this example.
4. CNOT: Constructed the 4×4 matrix manually and verified it against Qiskit's Operator.
5. Unitarity: Confirmed that CNOT is unitary using your Day 3 function.
"""