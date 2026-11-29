import pytest
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

from day7_statevector_explorer import inspect_statevector, prepare_bell_state


@pytest.mark.parametrize("bell_state, expected_probabilities, expected_statevector",[
    ("phi_plus", [0.5, 0.0, 0.0, 0.5], [+1/np.sqrt(2), 0, 0, +1/np.sqrt(2)]),
    ("phi_minus", [0.5, 0.0, 0.0, 0.5], [+1/np.sqrt(2), 0, 0, -1/np.sqrt(2)]),
    ("psi_plus", [0., 0.5, 0.5, 0.], [0, +1/np.sqrt(2), +1/np.sqrt(2), 0]),
    ("psi_minus", [0., 0.5, 0.5, 0.], [0, -1/np.sqrt(2), +1/np.sqrt(2), 0]),
])
def test_inspect_statevector_valid_cases(bell_state, expected_probabilities, expected_statevector):
    bell_circuit = prepare_bell_state(bell_state)
    state = Statevector.from_instruction(bell_circuit)
    result = inspect_statevector(state)
    assert np.allclose(result["statevector"], expected_statevector)
    assert np.allclose(result["qiskit_probabilities"], expected_probabilities)
    assert result["probabilities_match"]
    assert result["normalised"]


def test_invalid_state_inspection():
    phi_plus_circuit = prepare_bell_state("phi_plus")
    with pytest.raises(TypeError, match="Input must be a Qiskit Statevector"):
        inspect_statevector(phi_plus_circuit)
