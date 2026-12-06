# Week 16 — Quantum Operators and Unitary Transformations

**Status:** Completed and committed to GitHub  
**Project:** `week16_quantum_operators`  
**Focus:** Understanding quantum operators as matrix transformations, validating unitarity, composing operators, working with multi-qubit operators, and testing the implementation with `pytest`.

---

## Week 16 learning objectives

By the end of this week, the aim was to:

- Represent common quantum gates as NumPy matrices.
- Apply matrices to statevectors and compare NumPy results with Qiskit.
- Understand and test the unitary condition \(U^\dagger U = I\).
- Understand operator composition and why matrix multiplication order matters.
- Build multi-qubit operators using tensor products.
- Construct and validate a CNOT matrix.
- Use parameterised `pytest` tests to verify operator behaviour.
- Build a reusable Quantum Operator Explorer.

A consistent convention was used throughout:

- Qubit 0 (`q0`) is the **rightmost** bit.
- Qubit 1 (`q1`) is the **leftmost** bit.
- Two-qubit basis order is \([|00\rangle, |01\rangle, |10\rangle, |11\rangle]\).

## Day 1 — Understanding quantum operators

A quantum statevector represents a state. A quantum operator represents a transformation that acts on a state.

For a one-qubit state, the statevector has two amplitudes and a single-qubit operator is a \(2 \times 2\) matrix.

### Common one-qubit gate matrices

Pauli-X:

\[
X = \begin{bmatrix}0 & 1\\1 & 0\end{bmatrix}
\]

Pauli-Y:

\[
Y = \begin{bmatrix}0 & -i\\i & 0\end{bmatrix}
\]

Pauli-Z:

\[
Z = \begin{bmatrix}1 & 0\\0 & -1\end{bmatrix}
\]

Hadamard:

\[
H = \frac{1}{\sqrt{2}}
\begin{bmatrix}1 & 1\\1 & -1\end{bmatrix}
\]

### Important state transformations

\[
X|0\rangle = |1\rangle,\qquad Y|0\rangle = i|1\rangle
\]

\[
Z|0\rangle = |0\rangle,\qquad H|0\rangle = |+\rangle
\]

\[
X|+\rangle = |+\rangle,\qquad
Y|+\rangle = -i|-\rangle,\qquad
Z|+\rangle = |-\rangle
\]

\[
H|+\rangle = |0\rangle
\]

The factor \(-i\) in \(Y|+\rangle=-i|-\rangle\) is a global phase; it does not change measurement probabilities.

For example, \(Z|+\rangle=|-\rangle\). The amplitudes change from \([1/\sqrt{2},1/\sqrt{2}]\) to \([1/\sqrt{2},-1/\sqrt{2}]\), but the computational-basis probabilities remain \([0.5,0.5]\). The relative phase changes, not the magnitudes.

### Applying a gate using NumPy

A generic matrix application can be expressed as:

```python
def apply_gate_to_state(gate, state):
    return gate @ state
```

The `@` operator performs matrix multiplication. The dimensions must be compatible.

For one qubit:

- Statevector length: 2
- Operator dimensions: \(2 \times 2\)

For two qubits:

- Statevector length: 4
- Operator dimensions: \(4 \times 4\)

A single-qubit operation can also act on one qubit of a multi-qubit system by extending it with an identity operator using a tensor product.

---

## Day 2 — Applying operators with Qiskit

Qiskit's `Operator` class represents the matrix transformation associated with a circuit or gate.

```python
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector

qc = QuantumCircuit(1)
qc.h(0)

operator = Operator(qc)
```

Useful properties and operations:

- `operator.data` provides the underlying NumPy matrix.
- `Statevector([1, 0])` creates the state \(|0\rangle\).
- `operator @ state` applies the operator and returns a Qiskit `Statevector`.
- `Statevector.from_instruction(qc)` obtains the state produced by a circuit acting on its default all-zero initial state.

### Operator versus resulting statevector

These are related but different:

- `Operator(qc)` describes the full transformation performed by the circuit.
- `Statevector.from_instruction(qc)` describes the resulting state when the circuit is applied to the default initial state.

The operator can be applied to other input states as well.

For example:

```python
operator = Operator(qc)
initial_state = Statevector([1, 0])

operator_result = operator @ initial_state
```

### Circuit order matters

For a circuit that applies H and then X, the combined matrix is:

\[
XH
\]

The rightmost matrix acts first.

For a circuit that applies X and then H, the combined matrix is:

\[
HX
\]

Since \(XH \ne HX\), the order matters.

For the initial state \(|0\rangle\):

\[
XH|0\rangle = X|+\rangle = |+\rangle
\]

\[
HX|0\rangle = H|1\rangle = |-\rangle
\]

The resulting states are different.

### Two-qubit circuit example

For a circuit applying H to `q0`, followed by `CX(0, 1)`, the result depends on the input state.

Starting from \(|00\rangle\):

\[
|00\rangle \xrightarrow{H(q0)}
\frac{|00\rangle+|01\rangle}{\sqrt{2}}
\xrightarrow{CX(0,1)}
\frac{|00\rangle+|11\rangle}{\sqrt{2}}
\]

This is the Bell state \(\Phi^+\).

Starting from \(|10\rangle\):

\[
|10\rangle \xrightarrow{H(q0)}
\frac{|10\rangle+|11\rangle}{\sqrt{2}}
\xrightarrow{CX(0,1)}
\frac{|10\rangle+|01\rangle}{\sqrt{2}}
\]

This is \(\Psi^+\). The CNOT changes the `q1` bit when the rightmost control bit `q0` is 1.

The circuit's operator represents its action on every possible input, not just \(|00\rangle\).

### Adjoint recovery

For a unitary operator \(U\), applying its adjoint reverses the transformation:

\[
U^\dagger U = I
\]

Therefore:

\[
U^\dagger(U|\psi\rangle)=|\psi\rangle
\]

This was verified for the two-qubit Bell-preparation operator by applying its adjoint to the resulting states.

---

## Day 3 — Unitary operators and validation

A matrix \(U\) is unitary if:

\[
U^\dagger U = I
\]

The adjoint is the conjugate transpose:

\[
U^\dagger = (U^*)^T
\]

In NumPy, this can be calculated with:

```python
conj_transpose = np.conjugate(np.transpose(matrix))
```

For a complex matrix, taking only the transpose is not enough; the elements must also be complex-conjugated.

### Why unitarity matters

A unitary operator preserves the norm of every input state. For a normalized quantum state, this means the total measurement probability remains 1.

Individual measurement probabilities can change. For example, an operator can move probability from one basis outcome to another while preserving the total.

### Reusable unitarity validation

The reusable `is_unitary` helper checks that the input is a NumPy array, that it is square, and that its conjugate transpose multiplied by the matrix is the identity:

```python
def is_unitary(matrix):
    if not isinstance(matrix, np.ndarray):
        raise TypeError("Input must be a numpy array")

    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("Input must be a square matrix")

    conj_transpose = np.conjugate(np.transpose(matrix))
    unitary = conj_transpose @ matrix

    return np.allclose(unitary, np.eye(matrix.shape[0]))
```

`np.allclose` is used because floating-point calculations can contain small numerical differences.

The helper was checked against Pauli-X, Pauli-Y, Pauli-Z, Hadamard, and CNOT. These are unitary.

### A non-unitary scaling matrix

The example matrix was:

\[
A = \begin{bmatrix}1&0\\0&2\end{bmatrix}
\]

It is not unitary because:

\[
A^\dagger A =
\begin{bmatrix}1&0\\0&4\end{bmatrix}
\ne I
\]

Applied to \(|+\rangle\):

\[
A|+\rangle =
\frac{1}{\sqrt{2}}
\begin{bmatrix}1\\2\end{bmatrix}
\]

The total probability is:

\[
\left|\frac{1}{\sqrt{2}}\right|^2+
\left|\frac{2}{\sqrt{2}}\right|^2
=0.5+2=2.5
\]

This output is not normalized.

However, applying the same non-unitary matrix to \(|0\rangle\) gives \(|0\rangle\), which is normalized. This establishes an important distinction:

- **Unitarity** is a property of the operator and describes its action on every possible input.
- **Normalization** is a property of a particular output state.

A non-unitary operator can produce a normalized output for a particular input.

---

## Day 4 — Operator composition and order

When two operators are applied in sequence, their matrices are multiplied.

If the first operation is \(A\), followed by \(B\), the combined transformation is:

\[
BA
\]

The rightmost matrix acts first.

### Non-commutativity

In general:

\[
AB \ne BA
\]

For Pauli-X and Hadamard:

\[
XH \ne HX
\]

This was verified by applying both orders to \(|0\rangle\):

- H followed by X produces \(|+\rangle\).
- X followed by H produces \(|-\rangle\).

### Matrix multiplication versus element-wise multiplication

- `A @ B` performs matrix multiplication.
- `A * B` performs element-wise multiplication in NumPy.

Matrix multiplication is the operation required for composing quantum operators.

### Commutator

The commutator of two operators is:

\[
[A,B] = AB-BA
\]

If the commutator is the zero matrix, the operators commute. Their order does not change the combined operator.

A non-zero commutator means the operators do not commute in general. It does not mean that they must produce different outputs for every possible input state.

### Reusable composition function

```python
def compose_operators(first_operator, second_operator):
    return second_operator @ first_operator
```

The function's argument order describes the sequence: apply `first_operator`, then `second_operator`.

The composition function was tested by comparing its output with the expected matrix products and confirming that the two orders of X and H differ.

CNOT and SWAP were also compared. Their commutator was non-zero, confirming that these two operations do not commute in general.

---

## Day 5 — Tensor products and multi-qubit operators

A multi-qubit operator can be constructed from smaller operators using the tensor product.

In NumPy, `np.kron()` calculates the Kronecker (tensor) product.

For two qubits, using the convention that `q0` is the rightmost bit:

\[
I\otimes X
\]

applies X to `q0`, while:

\[
X\otimes I
\]

applies X to `q1`.

### NumPy construction

```python
I = np.array([
    [1, 0],
    [0, 1]
])

X = np.array([
    [0, 1],
    [1, 0]
])

operator_q0 = np.kron(I, X)
operator_q1 = np.kron(X, I)
```

Both resulting operators are \(4 \times 4\) matrices.

Their action on \(|00\rangle\) is:

\[
(I\otimes X)|00\rangle=|01\rangle
\]

\[
(X\otimes I)|00\rangle=|10\rangle
\]

Applying X to both separate qubits gives \(|11\rangle\). The order of these two operations does not matter because they act on different qubits:

\[
(X\otimes I)(I\otimes X)
=
(I\otimes X)(X\otimes I)
\]

### CNOT matrix

For `CX(0, 1)`, `q0` is the control (rightmost bit) and `q1` is the target (leftmost bit).

The basis mapping is:

| Input | Output |
|---|---|
| \(|00\rangle\) | \(|00\rangle\) |
| \(|01\rangle\) | \(|11\rangle\) |
| \(|10\rangle\) | \(|10\rangle\) |
| \(|11\rangle\) | \(|01\rangle\) |

The corresponding matrix, with columns representing the output for each input basis state, is:

\[
CNOT =
\begin{bmatrix}
1&0&0&0\\
0&0&0&1\\
0&0&1&0\\
0&1&0&0
\end{bmatrix}
\]

This manual matrix was compared with:

```python
qc = QuantumCircuit(2)
qc.cx(0, 1)

cnot_operator = Operator(qc)
```

The matrices matched, and the CNOT matrix passed the unitarity check.

---

## Day 6 — Testing quantum operators

The focus was on testing the behaviour of operators, not merely checking that code executes.

### CNOT tests

The test suite checked:

- CNOT operator dimensions are \(4 \times 4\).
- Applying CNOT to a state and then its adjoint recovers the original state.
- All four computational-basis states map to their expected outputs.

The four basis-state tests were parameterised with `pytest.mark.parametrize`.

### Unitarity tests

The unitary test covered:

- Pauli-X
- Pauli-Y
- Pauli-Z
- Hadamard
- CNOT

A separate negative test confirmed that the scaling matrix is not unitary.

### Testing principles used

- Use `np.allclose()` for floating-point arrays.
- Test expected outputs, not just dimensions or execution.
- Check all basis-state mappings for a small operator where practical.
- Include positive and negative cases.
- Parameterise tests when the same behaviour must be checked against multiple inputs.
- Verify that invalid input types and incompatible dimensions raise the intended exceptions.

The Day 6 tests passed.

---

## Day 7 — Quantum Operator Explorer capstone

The capstone brought together the week's concepts in a reusable function called `apply_operator_on_state`.

The function accepts a Qiskit `Operator` and a Qiskit `Statevector`, validates the inputs, applies the operator, calculates probabilities, and reports several checks.

### Function implementation

```python
import numpy as np
from qiskit.quantum_info import Operator, Statevector
from day3_unitary_validation import is_unitary


def apply_operator_on_state(operator, state):

    if not isinstance(operator, Operator):
        raise TypeError("Input operator must be a Qiskit Operator")

    if not isinstance(state, Statevector):
        raise TypeError("Input state must be a Qiskit Statevector")

    if operator.data.shape[1] != len(state.data):
        raise ValueError("Operator and statevector dimensions do not match")

    result = operator @ state

    probabilities = np.abs(result.data) ** 2

    numpy_result = operator.data @ state.data
    results_match = np.allclose(
        result.data,
        numpy_result
    )

    return {
        "resulting_statevector": result.data,
        "measurement_probabilities": probabilities,
        "results_match": results_match,
        "is_unitary": is_unitary(operator.data),
        "is_normalised": np.isclose(np.sum(probabilities), 1.0)
    }
```

### Meaning of the returned values

| Field | Meaning |
|---|---|
| `resulting_statevector` | State produced by applying the Qiskit operator |
| `measurement_probabilities` | Squared magnitudes of the resulting amplitudes |
| `results_match` | Whether the Qiskit and NumPy calculations agree |
| `is_unitary` | Whether the operator satisfies \(U^\dagger U=I\) |
| `is_normalised` | Whether this particular output has total probability 1 |

The NumPy calculation provides an independent comparison with Qiskit's operator application. Agreement between the two does not, by itself, establish that the operator is unitary or that the output is normalized.

### Parameterised test scenarios

Four operator/state combinations were tested:

| Operator | Input state | Expected unitary | Expected normalized |
|---|---|---:|---:|
| Hadamard | \(|0\rangle\) | True | True |
| CNOT | \(|01\rangle\) | True | True |
| Scaling matrix \(A\) | \(|0\rangle\) | False | True |
| Scaling matrix \(A\) | \(|+\rangle\) | False | False |

The scaling cases are especially important. They demonstrate that unitarity is a property of the operator, whereas normalization is checked for the particular output state.

### Input validation tests

The test suite also included:

- A two-qubit CNOT operator with a one-qubit statevector, expecting `ValueError` for incompatible dimensions.
- A plain Python list passed instead of a Qiskit `Operator`, expecting `TypeError`.
- A plain Python list passed instead of a Qiskit `Statevector`, expecting `TypeError`.

All capstone tests passed.

---

## Week 16 — Key takeaways

1. A statevector represents a quantum state; an operator represents a transformation.
2. Matrix dimensions must be compatible with the statevector dimensions.
3. Qiskit's `Operator` exposes its matrix through `.data`.
4. The adjoint is the complex-conjugate transpose, not just the transpose.
5. A unitary operator satisfies \(U^\dagger U=I\) and preserves state norms.
6. Individual measurement probabilities may change under a unitary operation, but their total remains 1 for a normalized input.
7. Operator composition uses matrix multiplication, and the rightmost matrix acts first.
8. Operators do not necessarily commute; order can change the result.
9. Tensor products build multi-qubit operators from single-qubit operators.
10. With the convention used here, `q0` is the rightmost bit in the basis ordering \([|00\rangle,|01\rangle,|10\rangle,|11\rangle]\).
11. Unitarity and output normalization are separate checks.
12. Parameterised tests make it practical to validate the same behaviour across multiple operators and states.

## Week 16 completion

Week 16 is complete. The code and tests were committed to GitHub.

The week moved from understanding individual gate matrices to composing and validating multi-qubit transformations, then consolidated those skills in a tested Python utility.
