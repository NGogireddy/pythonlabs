import numpy as np
import pytest
from day3_unitary_validation import is_unitary
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

qc = QuantumCircuit(2)
qc.cx(0, 1)

cnot = Operator(qc).data


@pytest.mark.parametrize("matrix, expected_result", [
    (np.array([[0, 1], [1, 0]]), True),
    ((1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]]), True),
    (np.array([[0, -1j], [1j, 0]]), True),
    (np.array([[1, 0], [0, -1]]), True),
    (np.array([[1, 0], [0, 2]]), False),
    (cnot, True),
    (np.array([[np.nan, 0], [0, 1]]), False),
])
def test_unitary_validation(matrix, expected_result):
    result = is_unitary(matrix)
    assert result == expected_result


def test_invalid_input():
    with pytest.raises(TypeError, match="Input must be a numpy matrix"):
        is_unitary([[1, 2], [2, 1]])


def test_invalid_dimension_input():
    with pytest.raises(ValueError, match="Input must be a numpy square matrix"):
        is_unitary(np.array([[1, 2, 3], [4, 5, 6]]))

