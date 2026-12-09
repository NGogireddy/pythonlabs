import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector

valid_gates = {"Pauli_X":"X", "Pauli_Y":"Y", "Pauli_Z":"Z", "Hadamard":"H"}


def get_operator_for_gate(gate):
    operator = None
    if isinstance(gate, str):
        if gate in valid_gates:
            operator = Operator.from_label(valid_gates[gate])
    if isinstance(gate, np.ndarray):
        if gate.ndim == 2 and gate.shape[0] == gate.shape[1]:
            operator = Operator(gate)
    if isinstance(gate, QuantumCircuit):
        operator = Operator(gate)
    return operator


def get_vector_for_state(state):
    statev = None
    if isinstance(state, Statevector) or isinstance(state, np.ndarray):
        statev = Statevector(state)
    return statev


def apply_transformation_on_state(gate, state):
    """
    Applies the gate on the state and returns the transformed state
    :param gate: A numpy array or quantum circuit or string
    :param state: A numpy array or Statevector
    :return: A Statevector
    """
    operator = get_operator_for_gate(gate)
    statev = get_vector_for_state(state)
    if isinstance(operator, Operator) and isinstance(statev, Statevector):
        if operator.data.shape[1] == statev.dim and operator.is_unitary():
            return operator @ statev
        else:
            raise ValueError("Gate and State do not align, check the number of qubits in both")
    else:
        raise TypeError("Check the inputs, first one should be a gate and second on should be a state")


# Building Hadamard gates in different ways
h_numpy_array = (1/np.sqrt(2)) * np.array([[1, 1], [1, -1]])

h_qc = QuantumCircuit(1)
h_qc.h(0)

zero_state_array = np.array([1, 0])
zero_state_vector = Statevector([1, 0])

# Checking transformation on different combinations
result_10 = apply_transformation_on_state(h_numpy_array, zero_state_array)
result_11 = apply_transformation_on_state(h_numpy_array, zero_state_vector)

result_20 = apply_transformation_on_state(h_qc, zero_state_array)
result_21 = apply_transformation_on_state(h_qc, zero_state_vector)

result_30 = apply_transformation_on_state("Hadamard", zero_state_array)
result_31 = apply_transformation_on_state("Hadamard", zero_state_vector)

print(result_10.data)
print(result_11.data)
print(result_20.data)
print(result_21.data)
print(result_30.data)
print(result_31.data)
