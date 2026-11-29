# Week 16 --- Quantum Operators and Unitary Transformations

## Why this week matters

In Week 15, you learned to inspect a quantum state using its
statevector, probabilities, density matrix, and Q-sphere visualisation.
The next step is to understand **how quantum operations transform those
states**.

This week introduces operators as matrices, connects NumPy matrix
multiplication with Qiskit's `Operator` and `Statevector` classes, and
explores why valid quantum gates are represented by unitary matrices.

The aim is not to repeat the Bell-state calculations from earlier weeks.
Instead, you will build reusable Python functions, compare independent
implementations, and test the mathematical properties of quantum
operators.

## Study approach

-   Aim for approximately **one hour per session**. Treat this as a
    guideline, not a deadline.
-   Each session should include a prediction or explanation before
    implementation.
-   Write and run the code yourself; use the review to refine your
    understanding.
-   Keep the work practical. Avoid re-deriving matrix calculations by
    hand once the underlying idea is clear.
-   Use ket notation with **q0 on the rightmost side**, and retain the
    computational basis ordering `[|00>, |01>, |10>, |11>]`.

## Environment and project setup

Continue using your existing Week 15 virtual environment and project
folder:

``` text
week15_qiskit_statevectors/
```

Create a separate folder for Week 16:

``` text
week16_quantum_operators/
```

Your existing environment already includes Qiskit, NumPy, pytest,
Matplotlib, and Seaborn. Reuse the environment if you prefer, or create
a new one and install the pinned dependencies from your requirements
file.

Suggested initial project structure:

``` text
week16_quantum_operators/
├── day1_operator_basics.py
├── day2_apply_operators.py
├── day3_unitary_validation.py
├── day4_operator_composition.py
├── day5_tensor_product_operators.py
├── day6_operator_tests.py
├── day7_operator_explorer.py
├── day7_operator_explorer_tests.py
├── requirements.txt
└── .gitignore
```

You may adjust the structure as the project develops.

------------------------------------------------------------------------

# Daily learning plan

## Day 1 --- Understanding quantum operators

**Quantum context:** A quantum state describes the system; an operator
describes a transformation that acts on that state.

### Concepts

-   Represent a one-qubit quantum gate as a matrix.
-   Review the Pauli-X, Pauli-Y, Pauli-Z, and Hadamard matrices.
-   Understand the relationship between matrix dimensions and the number
    of qubits.
-   Distinguish a statevector (a column vector) from an operator (a
    matrix).

### Practical work

-   Define the X, Y, Z, and H matrices using NumPy.
-   Apply each matrix to selected one-qubit statevectors.
-   Compare the results with the corresponding Qiskit circuit operations
    and `Statevector` outputs.

### Check your understanding

-   What is the shape of a one-qubit statevector?
-   What is the shape of a one-qubit operator?
-   Why does multiplying a 2×2 operator by a two-element statevector
    produce another two-element statevector?

**Deliverable:** `day1_operator_basics.py`, with NumPy matrices and
verified examples.

## Day 2 --- Applying operators with Qiskit

**Quantum context:** Qiskit can represent quantum operations
independently of circuit execution and measurement.

### Concepts

-   Introduce `qiskit.quantum_info.Operator`.
-   Construct an operator from a quantum circuit.
-   Inspect an operator's matrix representation using `.data`.
-   Apply an operator to a statevector using Qiskit.
-   Compare Qiskit's transformation with direct NumPy matrix
    multiplication.

### Practical work

-   Create simple circuits containing X, H, and combinations of gates.
-   Convert the circuits into `Operator` objects.
-   Apply the operator to an initial state.
-   Compare Qiskit's resulting statevector with the NumPy result.

### Check your understanding

-   What does `Operator(qc)` represent?
-   How is an operator different from a statevector?
-   Why should the NumPy and Qiskit results agree, allowing for
    floating-point tolerance?

**Deliverable:** `day2_apply_operators.py`, demonstrating equivalent
transformations with NumPy and Qiskit.

## Day 3 --- Unitary operators and validation

**Quantum context:** An ideal quantum gate must preserve the total
probability of a quantum state. Unitary operators provide this property.

### Concepts

-   Understand the conjugate transpose (dagger) of a complex matrix.
-   Understand the unitary condition: `U† U = I`.
-   Connect unitarity with preservation of statevector norm and total
    probability.
-   Distinguish a valid unitary gate from an arbitrary matrix.

### Practical work

-   Implement a NumPy helper that checks whether a matrix is unitary.
-   Test the helper against X, Y, Z, and H.
-   Try a deliberately non-unitary matrix and observe the result.
-   Compare your NumPy check with Qiskit's operator validity/unitarity
    facilities where available.

### Check your understanding

-   Why is the conjugate transpose needed rather than an ordinary
    transpose?
-   What does the identity matrix represent in the unitary condition?
-   Why does a unitary transformation preserve the norm of a
    statevector?

**Deliverable:** `day3_unitary_validation.py`, with a reusable
unitary-checking function and examples.

## Day 4 --- Operator composition and order of operations

**Quantum context:** Quantum circuits apply a sequence of gates. Matrix
multiplication represents that sequence, but the order of multiplication
matters.

### Concepts

-   Compose two or more operators using matrix multiplication.
-   Understand that the rightmost matrix acts first in a product such as
    `U2 @ U1`.
-   Compare circuit instruction order with the equivalent matrix
    product.
-   Explore non-commuting operations: in general, `AB` is not equal to
    `BA`.

### Practical work

-   Compare H followed by X with X followed by H.
-   Build both circuits in Qiskit.
-   Construct their operators and compare them with NumPy matrix
    products.
-   Use a statevector to observe the difference between the two
    sequences.

### Check your understanding

-   If a circuit applies H first and X second, which matrix acts first
    in the matrix product?
-   Why can changing gate order change the final state?
-   Are there cases where two operators commute?

**Deliverable:** `day4_operator_composition.py`, showing circuit order
and matrix order side by side.

## Day 5 --- Tensor products and multi-qubit operators

**Quantum context:** Multi-qubit gates act on a combined state space.
Tensor products let us build larger operators from smaller ones.

### Concepts

-   Review the tensor product using `np.kron`.
-   Construct two-qubit operators from one-qubit operators.
-   Understand why a two-qubit operator is a 4×4 matrix.
-   Relate tensor-product ordering to Qiskit's qubit convention: q0 is
    the rightmost ket bit.

### Practical work

-   Construct operators such as `I ⊗ X`, `X ⊗ I`, and `H ⊗ I` using
    NumPy.
-   Compare their action on two-qubit statevectors with equivalent
    Qiskit circuits.
-   Inspect the matrix representation of a CNOT circuit.
-   Verify the effect of the CNOT operator on selected
    computational-basis states.

### Check your understanding

-   Why does a two-qubit operator have four rows and four columns?
-   Why does `np.kron(q1_operator, q0_operator)` match the q0-rightmost
    convention?
-   How does a controlled operation differ from applying independent
    one-qubit gates?

**Deliverable:** `day5_tensor_product_operators.py`, with NumPy and
Qiskit comparisons.

## Day 6 --- Testing quantum operators

**Quantum context:** Mathematical properties give us meaningful tests
for quantum operations, beyond checking that code runs.

### Concepts

-   Test expected operator matrices and transformed statevectors.
-   Test unitarity and dimensions.
-   Use `np.allclose()` for matrix and vector comparisons.
-   Use `pytest.mark.parametrize` to test multiple gates and inputs.
-   Test invalid inputs and meaningful error messages.

### Practical work

Create a pytest module that tests: - X, Y, Z, and H operator matrices or
their expected transformations. - Unitary validation for known unitary
matrices. - Rejection of a deliberately non-unitary matrix. - Agreement
between NumPy and Qiskit transformations. - Correct dimensions for one-
and two-qubit operators.

Avoid testing implementation details such as the internal lines of a
helper function. Focus on its observable behaviour and mathematical
guarantees.

**Deliverable:** `day6_operator_tests.py`, with parameterised tests and
useful assertions.

## Day 7 --- Mini-capstone: Quantum Operator Explorer

**Quantum context:** Bring statevectors and operators together in a
reusable tool that inspects and validates quantum transformations.

### Project objective

Build a small Python module that accepts a quantum operator and an input
statevector, applies the transformation, and reports useful results.

### Suggested functionality

Create a function (or a small set of functions) that: 1. Validates that
the input operator and statevector have compatible dimensions. 2.
Applies the operator using NumPy. 3. Applies the same operator using
Qiskit. 4. Compares the resulting statevectors, allowing for
floating-point tolerance. 5. Checks whether the operator is unitary. 6.
Reports the input and output statevectors. 7. Reports the input and
output total probabilities.

### Testing

Use pytest to verify: - Known transformations produce expected
results. - NumPy and Qiskit agree. - Unitary operators preserve
statevector norm. - Invalid dimensions or unsupported inputs raise
meaningful exceptions. - Parameterised cases cover more than one
operator and input state.

### Final reflection

Be able to explain: - How an operator transforms a statevector. - Why
unitary matrices are important in quantum computing. - How matrix
multiplication order relates to circuit gate order. - How tensor
products extend single-qubit operators to multi-qubit systems.

**Deliverable:** `day7_operator_explorer.py` and its pytest module.

------------------------------------------------------------------------

# Week 16 completion checklist

-   [ ] I can distinguish a statevector from an operator.
-   [ ] I can represent common one-qubit gates as NumPy matrices.
-   [ ] I can construct and inspect Qiskit `Operator` objects.
-   [ ] I can apply an operator using both NumPy and Qiskit.
-   [ ] I can explain and test the unitary condition.
-   [ ] I understand how operator composition relates to circuit order.
-   [ ] I can construct multi-qubit operators using tensor products.
-   [ ] I have written parameterised pytest tests for operator
    behaviour.
-   [ ] I have completed the Quantum Operator Explorer capstone.

## Scope boundaries

This week focuses on operators and unitary transformations. It does
**not** attempt to cover quantum algorithms, noise models, hardware
execution, or advanced topics such as density-matrix channels. Those can
be introduced when the foundations are ready.

The goal is a solid, practical understanding of how quantum gates are
represented and applied---not rushing through a list of topics.
