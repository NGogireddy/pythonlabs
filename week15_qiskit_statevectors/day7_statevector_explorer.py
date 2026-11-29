import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector


def inspect_statevector(state):
    if not isinstance(state, Statevector):
        raise TypeError("Input must be a Qiskit Statevector")

    numpy_probabilities = np.abs(state.data) ** 2
    qiskit_probabilities = state.probabilities()

    return {
        "statevector": state.data,
        "numpy_probabilities": numpy_probabilities,
        "qiskit_probabilities": qiskit_probabilities,
        "probabilities_match": np.allclose(
            numpy_probabilities,
            qiskit_probabilities
        ),
        "total_probability": np.sum(numpy_probabilities),
        "normalised": np.isclose(np.sum(numpy_probabilities), 1.0)
    }


def prepare_bell_state(bell_state):
    bell_states = {'phi_plus', 'phi_minus', 'psi_plus', 'psi_minus'}
    if bell_state not in bell_states:
        raise ValueError("Not a valid bell state to prepare")
    qc = QuantumCircuit(2)

    if bell_state == 'phi_minus':
        qc.x(0)
    elif bell_state == "psi_plus":
        qc.x(1)
    elif bell_state == "psi_minus":
        qc.x(0)
        qc.x(1)
    qc.h(0)
    qc.cx(0, 1)

    return qc


phi_plus = prepare_bell_state("phi_plus")
state = Statevector.from_instruction(phi_plus)
result = inspect_statevector(state)
print(result)
assert result["probabilities_match"]
