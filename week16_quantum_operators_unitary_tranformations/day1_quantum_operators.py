import numpy as np
from qiskit.quantum_info import Operator, Statevector

X = np.array([
    [0, 1],
    [1, 0]
])

Y = np.array([
    [0, -1j],
    [1j, 0]
])

Z = np.array([
    [1, 0],
    [0, -1]
])

H = (1 / np.sqrt(2)) * np.array([
    [1, 1],
    [1, -1]
])

zero_state = np.array([1, 0])
one_state = np.array([0, 1])
plus_state = np.array([1, 1]) / np.sqrt(2)

print("X|0>:", X @ zero_state)
print("Y|0>:", Y @ zero_state)
print("Z|0>:", Z @ zero_state)
print("H|0>:", H @ zero_state)

x_operator = Operator.from_label('X')
y_operator = Operator.from_label('Y')
z_operator = Operator.from_label('Z')
h_operator = Operator.from_label('H')

assert np.allclose(X, x_operator.data)
assert np.allclose(Y, y_operator.data)
assert np.allclose(Z, z_operator.data)
assert np.allclose(H, h_operator.data)

gates = {
    'X':[np.array([[0, 1],[1, 0]]), x_operator],
    'Y':[np.array([[0, -1j],[1j, 0]]), y_operator],
    'Z':[np.array([[1, 0],[0, -1]]), z_operator],
    'H':[(1 / np.sqrt(2)) * np.array([[1, 1],[1, -1]]), h_operator],
}


def apply_gate_to_state(gate, state):
    return gate @ state


def apply_qiskit_gate_to_state(qiskit_operator, state):
    return qiskit_operator @ Statevector(state)


for key, gate in gates.items():
    print(f"Verifying {key} numpy gate and Operator")
    assert np.allclose(apply_gate_to_state(gate[0], zero_state), apply_qiskit_gate_to_state(gate[1], zero_state))
    assert np.allclose(apply_gate_to_state(gate[0], plus_state), apply_qiskit_gate_to_state(gate[1], plus_state))


"""
Week 16 - Day 1: Quantum Operators and Unitary Transformations

Learning Notes:

1. Quantum states are represented using statevectors, whereas quantum operators are represented using matrices.

2. An operator transforms a quantum state through matrix-vector multiplication. In NumPy, we can use the @ operator to 
   perform this operation.

3. Pauli-X, Y, Z and Hadamard (H) are commonly used quantum operators. Each operator transforms the input state 
   differently.

4. The Y operator can produce imaginary amplitudes. For example, Y|0> = i|1>. The imaginary factor is a global phase and 
    does not change the physical quantum state.

5. Applying different operators to the same state can produce different results. For example:
       X|+> = |+>
       Y|+> = -i|->
       Z|+> = |->
       H|+> = |0>

6. Qiskit's Operator provides a convenient way to represent quantum operators. The underlying matrix can be accessed
   using the .data attribute.

7. We can implement operator transformations using NumPy and compare the results with Qiskit's Operator. Using 
   np.allclose() helps verify that both implementations produce numerically equivalent results.

8. The dimensions of an operator must match the statevector dimensions for matrix multiplication to work.

9. Each additional qubit doubles the number of computational basis states. Therefore, an n-qubit statevector contains
   2^n amplitudes and a general n-qubit operator has dimensions 2^n x 2^n.

10. Single-qubit operators can also act on individual qubits within a multi-qubit system. We can use tensor products
    with identity operators to represent these transformations.
"""
