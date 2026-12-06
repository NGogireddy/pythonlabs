import numpy as np
from qiskit.quantum_info import Operator, Statevector
from day3_unitary_validation import is_unitary


def apply_operator_on_state(operator, state):

    if not isinstance(operator, Operator):
        raise TypeError("Input operator must be a Qiskit Operator")

    if not isinstance(state, Statevector):
        raise TypeError("Input state must be a Qiskit Statevector")

    if operator.data.shape[1] != len(state.data):
        raise ValueError("Operator and statevector dimensions do not match")

    result = operator @ state

    probabilities = np.abs(result.data) ** 2

    numpy_result = operator.data @ state.data
    results_match = np.allclose(
        result.data,
        numpy_result
    )

    return {
        "resulting_statevector": result.data,
        "measurement_probabilities": probabilities,
        "results_match": results_match,
        "is_unitary": is_unitary(operator.data),
        "is_normalised": np.isclose(np.sum(probabilities), 1.0)
    }


def test_invalid_operator():
    with pytest.raises(TypeError, match="")