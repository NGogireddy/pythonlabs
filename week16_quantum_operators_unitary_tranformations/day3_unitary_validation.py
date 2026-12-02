import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator


def is_unitary(matrix):
    """
    Checks if the input numpy matrix is a unitary matrix.
    :param matrix:
    :return: boolean
    """
    if not isinstance(matrix, np.ndarray):
        raise TypeError("Input must be a numpy matrix")
    if not (matrix.ndim == 2 and matrix.shape[0] == matrix.shape[1]):
        raise ValueError("Input must be a numpy square matrix")
    transpose = np.transpose(matrix)
    conj_transpose = np.conjugate(transpose)
    unitary = conj_transpose @ matrix

    return np.allclose(unitary, np.eye(matrix.shape[0]))


gates = {
    'X': np.array([[0, 1], [1, 0]]),
    'H': (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]]),
    'Y': np.array([[0, -1j], [1j, 0]]),
    'Z': np.array([[1, 0], [0, -1]]),
    'C': np.array([[1, 0], [0, 2]])
}

print("Unitary checks for the gates")
for gate, matrix in gates.items():
    print(f"Gate {gate}: {is_unitary(matrix)}")

qc = QuantumCircuit(2)
qc.cx(0, 1)
cnot_operator = Operator(qc)

print(is_unitary(cnot_operator.data))

scaling_matrix = np.array([
    [1, 0],
    [0, 2]
])

print(is_unitary(scaling_matrix))
