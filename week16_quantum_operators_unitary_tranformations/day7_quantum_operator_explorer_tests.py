import numpy as np
import pytest

from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector
from day7_quantum_operator_explorer import apply_operator_on_state


def test_operator_state_for_compatible_inputs():
    H = Operator.from_label("H")
    zero_state = Statevector([1, 0])

    assert apply_operator_on_state(H, zero_state)


def test_operator_state_for_incompatible_inputs():
    qc = QuantumCircuit(2)
    qc.cx(0, 1)

    cnot_operator = Operator(qc)
    zero_state = Statevector([1, 0])

    with pytest.raises(ValueError, match="Operator and statevector dimensions do not match"):
        apply_operator_on_state(cnot_operator, zero_state)


def test_operator_state_invalid_operator_type():
    zero_state = Statevector([1, 0])

    with pytest.raises(TypeError, match="Input operator must be a Qiskit Operator"):
        apply_operator_on_state([[1, 0], [0, 1]], zero_state)


def test_operator_state_invalid_state_type():
    H = Operator.from_label("H")

    with pytest.raises(TypeError, match="Input state must be a Qiskit Statevector"):
        apply_operator_on_state(H, [1, 0])


cnot_qc = QuantumCircuit(2)
cnot_qc.cx(0, 1)


@pytest.mark.parametrize("operator, state, expected_result", [
    (Operator.from_label("H"), Statevector([1, 0]), {
        "resulting_statevector": np.array([1 / np.sqrt(2), 1 / np.sqrt(2)]),
        "measurement_probabilities": np.array([0.5, 0.5]),
        "results_match": True,
        "is_unitary": True,
        "is_normalised": True,
    }),
    (Operator(cnot_qc), Statevector([0, 1, 0, 0]), {
        "resulting_statevector": np.array([0, 0, 0, 1]),
        "measurement_probabilities": np.array([0, 0, 0, 1]),
        "results_match": True,
        "is_unitary": True,
        "is_normalised": True,
    }),
    (Operator(np.array([[1, 0],[0, 2]])), Statevector([1, 0]), {
        "resulting_statevector": np.array([1, 0]),
        "measurement_probabilities": np.array([1, 0]),
        "results_match": True,
        "is_unitary": False,
        "is_normalised": True,
    }),
    (Operator(np.array([[1, 0], [0, 2]])), Statevector((1 / np.sqrt(2)) * np.array([1, 1])), {
        "resulting_statevector": (1 / np.sqrt(2)) * np.array([1, 2]),
        "measurement_probabilities": np.array([0.5, 2.0]),
        "results_match": True,
        "is_unitary": False,
        "is_normalised": False,
    }),
])
def test_apply_operator_on_state(operator, state, expected_result):

    result = apply_operator_on_state(operator, state)

    assert np.allclose(result["resulting_statevector"], expected_result["resulting_statevector"])
    assert np.allclose(
        result["measurement_probabilities"],
        expected_result["measurement_probabilities"]
    )
    assert result["results_match"] == expected_result["results_match"]
    assert result["is_unitary"] == expected_result["is_unitary"]
    assert result["is_normalised"] == expected_result["is_normalised"]
