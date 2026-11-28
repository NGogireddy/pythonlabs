import numpy as np
import pytest

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from bell_states import prepare_bell_state


@pytest.mark.parametrize(
    "bell_state, expected_state",
    [
        # Add your four test cases here
        ('phi_plus', [+1/np.sqrt(2), 0, 0, +1/np.sqrt(2)]),
        ('phi_minus', [+1/np.sqrt(2), 0, 0, -1/np.sqrt(2)]),
        ('psi_plus', [0, +1/np.sqrt(2), +1/np.sqrt(2), 0]),
        ('psi_minus', [0, -1/np.sqrt(2), +1/np.sqrt(2), 0]),
    ]
)
def test_prepare_bell_state(bell_state, expected_state):
    result = prepare_bell_state(bell_state)
    state = Statevector.from_instruction(result)
    assert isinstance(result, QuantumCircuit)
    assert np.allclose(state.data, expected_state)
    assert np.isclose(state.probabilities().sum(), 1.0)


def test_prepare_bell_state_invalid_input():
    with pytest.raises(ValueError,  match="Not a valid bell state to prepare"):
        prepare_bell_state('invalid_input')

