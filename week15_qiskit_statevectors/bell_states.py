from qiskit import QuantumCircuit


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
