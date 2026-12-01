import numpy as np

from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector

qc = QuantumCircuit(1)
qc.h(0)

# Approach A: Convert circuit to an operator
operator = Operator(qc)

print("Operator matrix:")
print(operator.data)

initial_state = Statevector([1, 0])

operator_result = operator @ initial_state

print("\nOperator result:")
print(operator_result.data)

# Approach B: Directly obtain statevector
statevector_result = Statevector.from_instruction(qc)

print("\nDirect statevector result:")
print(statevector_result.data)

# Verify both approaches
assert np.allclose(
    operator_result.data,
    statevector_result.data
)

new_state = Statevector([0, 1])
new_operator_result = operator @ new_state

print("\nNew Operator result:")
print(new_operator_result.data)

"""
Operator with multiple instructions
"""

qc = QuantumCircuit(1)
qc.h(0)
qc.x(0)

operator = Operator(qc)

print("Combined operator:")
print(operator.data)

initial_state = Statevector([1, 0])

operator_result = operator @ initial_state
direct_result = Statevector.from_instruction(qc)

print("\nOperator result:")
print(operator_result.data)

print("\nDirect result:")
print(direct_result.data)

assert np.allclose(operator_result.data, direct_result.data)
"""
In quantum computing, gate order matters because matrix multiplication is generally non-commutative. HX <> XH

Commutator: [H,X]=HX-XH
A zero commutator means the two operators commute, so reversing their order does not change the combined operator.
"""

H = Operator.from_label('H')
X = Operator.from_label('X')

commutator = H @ X - X @ H

print("Commutator:")
print(commutator)

assert not np.allclose(commutator, np.zeros((2, 2)))

"""
Operators on 2 qubits
"""

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

operator = Operator(qc)

print("\nOperator dimensions:", operator.data.shape)
print("\nOperator matrix:")
print(operator.data)

initial_states = {
    "00": Statevector([1, 0, 0, 0]),
    "01": Statevector([0, 1, 0, 0]),
    "10": Statevector([0, 0, 1, 0]),
    "11": Statevector([0, 0, 0, 1])
}

for name, state in initial_states.items():
    result = operator @ state
    print(f"\nInput |{name}>:")
    print(result.data)

"""
The 4X4 operator is 4 columns of the bell states corresponding to the 4 basis states in the order of 00, 01, 10, 11. 
It is a Bell-state preparation circuit.

Significance: 
    It creates entanglement: Starting with |00>, the circuit produces phi_plus Neither qubit has a definite individual 
    measurement result, but their results are perfectly correlated: if you measure one as 0, the other is 0; if you 
    measure one as 1, the other is 1.
    
    Before the circuit, we have the computational basis: After applying the circuit to those four inputs, we obtain four 
    Bell states. This means the operator is effectively a transformation from the computational to a Bell-state basis
    
    The operator is reversible: Because the circuit consists of unitary gates, we can reverse it
    inverse_operator = operator.adjoint()
    Applying the inverse to a Bell state recovers its original computational-basis state
    
"""

"""
A quantum operator and its inverse are related through U * U' = U' * U = I

For a unitary quantum operator U' = U

"""

bell_state = operator @ Statevector([1, 0, 0, 0])
recovered_state = operator.adjoint() @ bell_state

print("\nRecovered state: ", recovered_state.data)

identity = operator.adjoint() @ operator

print(f"\nIdentity: {identity.data}")
print(np.allclose(identity.data, np.eye(4)))

initial_states = {
    "00": Statevector([1, 0, 0, 0]),
    "01": Statevector([0, 1, 0, 0]),
    "10": Statevector([0, 0, 1, 0]),
    "11": Statevector([0, 0, 0, 1])
}

print("\nVerifying adjoint operator for all 4 bell states to verify it gives original basis state")
for name, state in initial_states.items():
    result = operator @ state
    original = operator.adjoint() @ result
    print(f"Input |{name}>:", np.allclose(original, state))

