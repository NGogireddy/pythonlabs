import pytest
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector
from day2_quantum_operator_representation import get_operator_for_gate, get_vector_for_state, \
    apply_transformation_on_state


qc=QuantumCircuit(1)
qc.x(0)


@pytest.mark.parametrize("gate, expected_result", [
    ("Pauli_X", Operator(np.array([[0, 1], [1, 0]]))),
    (np.array([[0, 1], [1, 0]]), Operator(np.array([[0, 1], [1, 0]]))),
    (qc, Operator(np.array([[0, 1], [1, 0]]))),
    ("X", None),
    (np.array([1, 0]), None),
])
def test_get_operator_for_gate(gate, expected_result):
    result = get_operator_for_gate(gate)
    assert result == expected_result


@pytest.mark.parametrize("state, expected_result", [
    (np.array([1, 0]), Statevector([1, 0])),
    (Statevector([1, 0]), Statevector([1, 0])),
    ([1, 0], None),
])
def test_get_vector_for_state(state, expected_result):
    result = get_vector_for_state(state)
    assert result == expected_result


@pytest.mark.parametrize("gate, state, expected_result", [
    ("Pauli_X", Statevector([1, 0]), Statevector([0, 1])),
])
def test_apply_transformation_on_gate_valid_inputs(gate, state, expected_result):
    result = apply_transformation_on_state(gate, state)
    assert result == expected_result
    assert np.isclose(np.sum(result.probabilities()), 1.)


def test_apply_transformation_on_gate_scaling_operator():
    gate = np.array([[1, 0], [0, 2]])
    statev = Statevector([0, 1])
    with pytest.raises(ValueError, match="Gate and State do not align, check the number of qubits in both"):
        apply_transformation_on_state(gate, statev)


def test_apply_transformation_on_gate_incompatible_state():
    qc = QuantumCircuit(2)
    qc.cx(0, 1)
    statev = Statevector([0, 1])
    with pytest.raises(ValueError, match="Gate and State do not align, check the number of qubits in both"):
        apply_transformation_on_state(qc, statev)


def test_apply_transformation_on_gate_invalid_gate():
    with pytest.raises(TypeError, match="Check the inputs, first one should be a gate and second on should be a state"):
        apply_transformation_on_state("abc", Statevector([0, 1]))


def test_apply_transformation_on_gate_invalid_state():
    with pytest.raises(TypeError, match="Check the inputs, first one should be a gate and second on should be a state"):
        apply_transformation_on_state("Hadamard", [0, 1])

