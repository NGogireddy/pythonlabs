import pytest
import numpy as np
from qiskit.quantum_info import Operator, Statevector
from day1_operator_practice import is_normalised, is_unitary


# Building gates through numpy
x = np.array([[0, 1], [1, 0]])
h = (1/np.sqrt(2)) * np.array([[1, 1], [1, -1]])
s = np.array([[1, 0], [0, 2]])

# Building same gates using operator
X = Operator(x)
H = Operator(h)
S = Operator(s)

# Base state vector we are going to work with
zero_state = Statevector([1, 0])
one_state = Statevector([0, 1])


@pytest.mark.parametrize("state, expected_result", [
    (X @ zero_state, np.True_),
    (H @ zero_state, np.True_),
    (S @ zero_state, np.True_),
    (S @ one_state, np.False_),
])
def test_is_normalised(state, expected_result):
    result = is_normalised(state)
    assert result is expected_result


@pytest.mark.parametrize("operator, expected_result", [
    (X, True),
    (H, True),
    (S, False),
])
def test_is_unitary(operator, expected_result):
    result = is_unitary(operator)
    assert result is expected_result


def test_is_normalised_exception_case():
    with pytest.raises(TypeError, match="Parameter should be an instance of Statevector"):
        is_normalised(x)


def test_is_unitary_exception_case():
    with pytest.raises(TypeError, match="Parameter should be an instance of Operator"):
        is_unitary(zero_state)
