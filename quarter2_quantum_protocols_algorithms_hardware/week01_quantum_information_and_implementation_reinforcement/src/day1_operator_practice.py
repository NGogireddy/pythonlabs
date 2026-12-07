import numpy as np
from qiskit.quantum_info import Operator, Statevector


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


# Applying operators on the state vector
def apply_operator_on_state(operator, state):
    if not isinstance(operator, Operator):
        raise TypeError("First parameter should be an instance of Operator")
    if not isinstance(state, Statevector):
        raise TypeError("Second parameter should be an instance of Statevector")
    return operator @ state


def is_unitary(operator):
    if not isinstance(operator, Operator):
        raise TypeError("Parameter should be an instance of Operator")
    return np.allclose(operator.adjoint() @ operator, np.eye(operator.data.shape[0]))


def is_normalised(state):
    if not isinstance(state, Statevector):
        raise TypeError("Parameter should be an instance of Statevector")
    return np.isclose(np.sum(np.abs(state.data) ** 2), 1)


X_on_zero = apply_operator_on_state(X, zero_state)
H_on_zero = apply_operator_on_state(H, zero_state)
S_on_zero = apply_operator_on_state(S, zero_state)

print(X_on_zero)
print(H_on_zero)
print(S_on_zero)

print(is_unitary(H))
print(is_unitary(S))

print(is_normalised(X_on_zero))
print(is_normalised(S @ Statevector([0, 1])))

"""
Learning: 
A quantum gate must preserve the norm of every possible input state. A normalised output for one particular input is 
not sufficient evidence of unitarity.
"""