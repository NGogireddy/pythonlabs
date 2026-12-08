import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector

valid_gates = {"Pauli_X":"X", "Pauli_Y":"Y", "Pauli_Z":"Z", "Hadamard":"H"}


def apply_transformation_on_state(gate, state):
    """
    Applies the gate on the state and returns the transformed state
    :param gate: A numpy array or quantum circuit or StateVector
    :param state: A numpy array
    :return: A numpy array
    """
    operator = None
    statev = None
    if isinstance(gate, str):
        if gate in valid_gates:
            operator = Operator.from_label(valid_gates[gate])
    if isinstance(gate, np.ndarray):
        if gate.ndim == 2 and gate.shape[0] == gate.shape[1]:
            operator = Operator(gate)
    if isinstance(gate, QuantumCircuit):
        operator = Operator(gate)
    if isinstance(state, Statevector) or isinstance(state, np.ndarray):
        statev = Statevector(state)
    if isinstance(operator, Operator) and isinstance(statev, Statevector):
        if operator.shape[0] == statev.shape[0] and operator.is_unitary():
            return operator @ statev
    else:
        return None

