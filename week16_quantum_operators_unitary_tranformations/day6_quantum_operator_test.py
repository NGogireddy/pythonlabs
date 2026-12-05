import numpy as np
import pytest

from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector
from day3_unitary_validation import is_unitary


def test_cnot_operator_dimensions():
    qc = QuantumCircuit(2)
    qc.cx(0, 1)

    cnot_operator = Operator(qc)

    assert cnot_operator.data.shape == (4, 4)



def test_cnot_adjoint_recovers_original_state():
    qc = QuantumCircuit(2)
    qc.cx(0, 1)

    cnot_operator = Operator(qc)
    initial_state = Statevector([0, 1, 0, 0])

    transformed_state = cnot_operator @ initial_state
    recovered_state = cnot_operator.adjoint() @ transformed_state

    assert np.allclose(recovered_state.data, initial_state.data)


@pytest.mark.parametrize(
    "initial_state, expected_state",
    [
        ([1, 0, 0, 0], [1, 0, 0, 0]),  # |00> -> |00>
        ([0, 1, 0, 0], [0, 0, 0, 1]),  # |01> -> |11>
        ([0, 0, 1, 0], [0, 0, 1, 0]),  # |10> -> |10>
        ([0, 0, 0, 1], [0, 1, 0, 0]),  # |11> -> |01>
    ]
)
def test_cnot_all_basis_states(initial_state, expected_state):
    qc = QuantumCircuit(2)
    qc.cx(0, 1)

    cnot_operator = Operator(qc)

    initial = Statevector(initial_state)
    expected = Statevector(expected_state)

    result = cnot_operator @ initial
    assert np.allclose(result.data, expected.data)


cnot_qc = QuantumCircuit(2)
cnot_qc.cx(0, 1)


@pytest.mark.parametrize(
    "operator",
    [
        Operator.from_label("X").data,
        Operator.from_label("Y").data,
        Operator.from_label("Z").data,
        Operator.from_label("H").data,
        Operator(cnot_qc).data
    ]
)
def test_unitary_operators(operator):
    assert is_unitary(operator)


def test_non_unitary_operator():
    scaling_operator = np.array([
        [1, 0],
        [0, 2]
    ])

    assert not is_unitary(scaling_operator)
