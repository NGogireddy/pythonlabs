# Week 01 – Quantum Information and Implementation Reinforcement

## 1. Objective

Strengthen independent implementation confidence when working with quantum operators using Python, NumPy and Qiskit.

The objective was to independently construct an operator using different representations, apply it to a quantum state, and validate the resulting transformation.

## 2. Concepts and Implementation

### 2.1 Operator Construction

Explored three approaches to constructing Qiskit `Operator` objects:

- `Operator.from_label()` – constructing an operator from a named quantum gate.
- `Operator(numpy_array)` – constructing an operator from a NumPy matrix.
- `Operator(quantum_circuit)` – constructing an operator from a quantum circuit.

The Pauli-X gate was used to demonstrate that different representations can describe the same underlying mathematical transformation.

### 2.2 State Construction

Explored two approaches to representing quantum states:

- Qiskit `Statevector` objects.
- NumPy arrays converted into Qiskit `Statevector` objects.

### 2.3 Applying Transformations

Implemented functions with separate responsibilities:

- `get_operator_for_gate()` – constructs an operator from a supported gate representation.
- `get_vector_for_state()` – converts a supported state representation into a Qiskit `Statevector`.
- `apply_transformation_on_state()` – validates the operator and state, checks compatibility and unitarity, and applies the transformation.

The implementation supports named gates, NumPy matrices and quantum circuits as operator inputs.

## 3. Validation and Testing

Implemented pytest test cases covering:

| Area | Validation |
|---|---|
| Operator construction | Named gate, NumPy matrix and quantum circuit representations |
| Invalid operator input | Unsupported gate name and invalid matrix dimensions |
| State construction | NumPy array and Qiskit Statevector |
| Invalid state input | Unsupported Python list |
| State transformation | Pauli-X transformation on a valid state |
| Normalisation | Resulting statevector has total probability of 1 |
| Non-unitary operator | Scaling operator is rejected |
| Dimension compatibility | Two-qubit operator with a one-qubit state is rejected |
| Invalid gate | Appropriate TypeError is raised |
| Invalid state | Appropriate TypeError is raised |

All implemented pytest test cases passed.

Run the tests from the Week 01 project directory:

```bash
python -m pytest -v
```

## 4. Key Learning Outcomes

- Reinforced the different ways of constructing Qiskit `Operator` objects.
- Understood that different representations can describe the same underlying quantum transformation.
- Practised converting NumPy arrays into Qiskit quantum information objects.
- Applied operators to quantum states using Qiskit.
- Reinforced validation of operator dimensions and unitarity.
- Used Python exception handling to distinguish invalid input types from incompatible values.
- Applied pytest parameterisation to validate multiple input representations.

## 5. Implementation Design Observations

The implementation separates operator construction, state construction and transformation execution into individual functions.

This separation makes the responsibilities clearer and allows the individual functions to be tested independently.

The implementation focuses on the requirements of this exercise rather than attempting to provide a comprehensive operator validation framework.

## 6. Week 01 Outcome

**Status: Completed**

The objective of independently constructing operators using different representations, applying them to quantum states and validating the results was achieved.

The implementation and its tests provide practical evidence of reinforced Qiskit operator-construction patterns and quantum state manipulation.

## 7. Next Week

**Week 02 – Quantum Teleportation**

The next objective is to understand and implement the quantum teleportation protocol, exploring shared entanglement, Bell-basis operations, measurement, classical communication and conditional corrections.