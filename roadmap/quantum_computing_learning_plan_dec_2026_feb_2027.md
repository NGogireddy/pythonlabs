# Quantum Computing Learning Plan --- December 2026 to February 2027

**Plan status:** Agreed working plan, December 2026\
**Strategic baseline:** Quantum Computing Career Transition --- Master
Roadmap (2026--2029)\
**Current position:** Week 16 completed; Week 17 is next\
**Repository:** `NGogireddy/pythonlabs`\
**Learning pace:** Flexible; approximately 45--60 minutes when
available, not a daily requirement

------------------------------------------------------------------------

## 1. Purpose and intended outcome

This three-month plan moves from the completed quantum fundamentals and
operator work towards stronger independent implementation, a broader
understanding of quantum computing capabilities, and practical exposure
to quantum algorithms and hardware.

By the end of February 2027, the intended outcomes are:

1.  Improved confidence translating quantum concepts into independent
    Python, NumPy and Qiskit implementations.
2.  A stronger understanding of quantum information protocols, including
    teleportation and superdense coding.
3.  An introductory but practical understanding of selected quantum
    algorithms and the problems they address.
4.  A grounded understanding of current quantum hardware, noise,
    transpilation and execution constraints.
5.  Progress towards relevant IBM learning credentials.
6.  A coherent set of tested projects and notes in
    `NGogireddy/pythonlabs`.

The plan is objective-led. Weekly topics are a guide; progress and
demonstrated understanding matter more than completing every task on a
fixed date.

## 2. Starting point

The learner has completed 16 weeks of learning.

### Existing foundations

-   Python engineering foundations, data contracts, testing and
    performance-related practices.
-   NumPy and numerical computing.
-   Linear algebra and matrix operations.
-   Complex numbers and quantum amplitudes.
-   Quantum states, gates, measurement, phase, tensor products and Bell
    states.
-   Qiskit circuits and Aer simulation.
-   Statevector inspection, probabilities, density matrices and Q-sphere
    visualisation.
-   Quantum operators, unitarity, adjoints, composition, commutators,
    tensor products and CNOT.
-   A tested Quantum Operator Explorer project.

### Important implementation clarification

The learner has a strong conceptual understanding of operators. In a
recent exercise, the uncertainty was not how to construct a scaling
matrix using NumPy; it was how to create a Qiskit `Operator` from that
NumPy array. The relevant construction pattern is:

``` python
operator = Operator(numpy_array)
```

Earlier work had explicitly practised `Operator.from_label(...)` and
`Operator(quantum_circuit)`. The next stage should reinforce
implementation patterns such as these when they are relevant, without
assuming that an API recall issue means the underlying concept is not
understood.

### Existing conventions

-   Use ket notation with `q0` as the rightmost bit.
-   Use the two-qubit computational basis ordering `|00>`, `|01>`,
    `|10>`, `|11>` when discussing the statevector.
-   Be explicit about Qiskit's qubit ordering and little-endian display
    conventions where they matter.
-   Use NumPy and Qiskit comparisons to validate results, while
    understanding what each result represents.

## 3. Learning method

The agreed default is objective-led learning.

1.  The weekly task begins with a problem, objective or expected
    outcome.
2.  The learner attempts it independently.
3.  Do not automatically supply hints, step-by-step instructions or the
    solution.
4.  The learner asks for guidance when needed.
5.  After the attempt, review the reasoning, implementation, tests and
    results.
6.  Reinforce useful implementation patterns and API usage where
    appropriate.
7.  Keep mathematical understanding and practical implementation
    connected.

A useful mental sequence is:

**Problem → Mathematical model → Implementation → Tests and validation →
Explanation**

This is a guide rather than a rigid checklist for every exercise.

### Pace

-   Aim for approximately 45--60 minutes when available.
-   This is not a daily commitment.
-   Busy days and breaks are expected.
-   Do not create a backlog when a week takes longer.
-   Adjust the plan to the learner's actual progress.

## 4. Month 1 --- Quantum information and implementation confidence

**Planning period:** December 2026\
**Primary outcome:** Strengthen independent implementation and apply
quantum information concepts through protocols.

### Learning objectives

-   Reinforce construction of Qiskit operators from labels, circuits and
    NumPy arrays.
-   Independently apply operators and validate dimensions and
    mathematical properties.
-   Understand quantum teleportation and its relationship to
    entanglement and classical communication.
-   Understand superdense coding and how shared entanglement changes
    communication capability.
-   Explore CHSH and the Bell inequality as evidence of quantum
    correlations.
-   Work towards the IBM Basics of Quantum Information credential.

### Suggested weekly progression

#### Week 1 --- Implementation patterns and operator practice

**Objective:** Given an operator-related problem, independently choose
how to represent and construct the operator, apply it to a state and
validate the result.

Potential areas to use when relevant: - `Operator.from_label(...)` -
`Operator(quantum_circuit)` - `Operator(numpy_array)` - Matrix
dimensions and statevector compatibility. - Unitarity and state
normalisation. - Comparing Qiskit and NumPy results.

**Expected evidence:** A small independent implementation and tests that
demonstrate correct construction and application. Do not repeat the
entire Week 16 project.

#### Week 2 --- Quantum teleportation

**Objective:** Explain and implement the quantum teleportation protocol.

Understand: - The roles of the sender and receiver. - Shared
entanglement. - Bell-basis operations and measurement. - Classical
communication. - Conditional corrections. - Why teleportation does not
mean faster-than-light communication or copying an unknown quantum
state.

**Expected evidence:** A working circuit or simulation, tests and a
clear explanation of the protocol.

#### Week 3 --- Superdense coding

**Objective:** Explain and implement superdense coding.

Understand: - The shared Bell pair. - Encoding two classical bits
through operations on one qubit. - Bell-basis decoding. - The role of
entanglement and classical information.

**Expected evidence:** A tested implementation that demonstrates all
four possible two-bit messages.

#### Week 4 --- CHSH and cumulative review

**Objective:** Understand how CHSH tests correlations that cannot be
explained by local hidden-variable models under the relevant
assumptions.

Explore: - Measurement settings and correlations. - Classical CHSH bound
versus the quantum prediction. - How the Bell state and measurement
basis affect outcomes. - The distinction between mathematical prediction
and finite-shot experimental results.

**Expected evidence:** A small simulation or numerical experiment, plus
an explanation of the result and a review of the month's implementation
patterns.

### Month 1 certification milestone

**Target:** IBM Basics of Quantum Information badge.

The course is intended to support learning in quantum states,
measurement, circuits, entanglement, teleportation, superdense coding
and CHSH.

Before treating the credential as complete: - Verify the current course
and badge requirements on IBM's official learning platform. - Complete
the required course content and assessment. - Record the achievement and
date in the learning log.

**Month 1 completion criteria**

-   Can explain the teleportation and superdense coding protocols.
-   Can independently construct and test at least one protocol.
-   Can explain the purpose of CHSH and interpret a basic result.
-   Can select an appropriate Qiskit operator-construction method for a
    given input.
-   Has completed the IBM badge, or recorded precisely what remains
    before attempting it.

## 5. Month 2 --- Quantum algorithms and computational capabilities

**Planning period:** January 2027\
**Primary outcome:** Understand selected quantum algorithms, their
intended problem classes and their limitations; independently implement
at least one.

### Learning objectives

-   Understand the idea of quantum query algorithms and computational
    advantage.
-   Study Deutsch-Jozsa as an introductory query algorithm.
-   Understand Grover's unstructured search algorithm.
-   Understand the oracle, diffusion operation and amplitude
    amplification.
-   Explore the Quantum Fourier Transform.
-   Understand the high-level connection between QFT and Shor's
    algorithm.
-   Compare quantum approaches with classical alternatives.
-   Avoid assuming that a theoretical advantage automatically produces a
    practical advantage on current hardware.

### Suggested weekly progression

#### Week 1 --- Query algorithms and Deutsch-Jozsa

**Objective:** Explain the problem addressed by a query algorithm and
implement a small Deutsch-Jozsa example.

Focus: - Oracle concept. - Constant versus balanced functions. -
Interference and measurement. - What the algorithm demonstrates and what
it does not demonstrate about practical speed-up.

**Expected evidence:** A small tested circuit and an explanation of its
result.

#### Week 2 --- Grover's search: principles

**Objective:** Explain how Grover's algorithm increases the probability
of measuring a marked solution.

Focus: - Search problem and oracle. - Phase marking. - Diffusion
operator. - Amplitude amplification. - Iteration count and success
probability.

**Expected evidence:** A mathematical or circuit-level explanation,
supported by a small example.

#### Week 3 --- Grover's search: independent implementation

**Objective:** Independently implement a small Grover search example and
investigate how the number of iterations affects the output.

Focus: - Circuit construction. - State preparation. - Oracle and
diffusion. - Measurement and shot counts. - Expected versus observed
probabilities. - Limitations of small simulations.

**Expected evidence:** Tested code, a small experiment and a short
interpretation of results.

#### Week 4 --- QFT and introduction to Shor's algorithm

**Objective:** Understand the role of the Quantum Fourier Transform in
quantum algorithms and explain the high-level structure of Shor's
factoring algorithm.

Focus: - Fourier transform intuition. - Phase and periodicity. - QFT
circuit structure. - Why period finding is relevant to factoring. - The
difference between understanding the algorithm and implementing a
practical fault-tolerant factoring system.

**Expected evidence:** A small QFT experiment or circuit and a
conceptual explanation of Shor's algorithm.

### Supporting learning resource

IBM's Fundamentals of Quantum Algorithms learning material may be used
as a supporting resource. Check current course availability, content and
badge status before planning credential completion.

### Month 2 completion criteria

-   Can explain the problem addressed by Deutsch-Jozsa and Grover.
-   Can explain the oracle and diffusion operator in Grover's algorithm.
-   Has independently implemented at least one selected algorithm.
-   Can interpret measurement probabilities and finite-shot results.
-   Can explain the purpose of QFT and its connection to Shor's
    algorithm.
-   Can discuss at least one limitation or classical comparison for the
    algorithms studied.

## 6. Month 3 --- Quantum hardware, noise and practical execution

**Planning period:** February 2027\
**Primary outcome:** Understand how actual quantum hardware differs from
ideal simulation and gain practical familiarity with execution
workflows.

### Learning objectives

-   Understand the physical nature of qubits at an introductory level.
-   Compare broad characteristics of different hardware technologies.
-   Understand decoherence, gate errors and measurement errors.
-   Explore noise models and their effects on circuit outcomes.
-   Understand transpilation, coupling constraints and circuit depth.
-   Become familiar with Qiskit Runtime and its Sampler and Estimator
    primitives.
-   Compare ideal simulation, noisy simulation and hardware execution
    where access permits.

### Suggested weekly progression

#### Week 1 --- Physical qubits and hardware landscape

**Objective:** Explain how physical quantum computers represent and
manipulate qubits, and identify broad differences between hardware
approaches.

Explore: - Physical realisations of qubits. - Superconducting and
trapped-ion approaches at a high level. - Control, coherence and
measurement. - Why physical qubits are imperfect.

**Expected evidence:** A concise comparison of selected hardware
technologies and their trade-offs.

#### Week 2 --- Noise, decoherence and error mitigation

**Objective:** Investigate how noise changes the output of a quantum
circuit.

Explore: - Decoherence and loss of coherence. - Gate and measurement
errors. - Noise models in simulation. - Error mitigation at an
introductory level. - Difference between error mitigation and quantum
error correction.

**Expected evidence:** A small noisy-versus-ideal simulation and an
explanation of the observed differences.

#### Week 3 --- Transpilation and Qiskit Runtime

**Objective:** Understand how a logical quantum circuit is adapted to a
particular backend and how execution workflows are managed.

Explore: - Transpilation. - Basis gates and coupling maps. -
Connectivity and circuit depth. - Backend constraints. - Qiskit Runtime
concepts. - Sampler and Estimator at an introductory level.

**Expected evidence:** A circuit-transpilation experiment and a concise
explanation of how backend constraints change a circuit.

#### Week 4 --- Simulator and hardware comparison

**Objective:** Select a suitable small experiment and compare ideal
simulation, noisy simulation and hardware execution where access is
available.

Explore: - Backend selection and execution constraints. - Shot counts
and result interpretation. - Variation between repeated runs. - Hardware
noise and circuit limitations. - Reproducibility and documenting
experimental conditions.

**Expected evidence:** A short experiment report with circuit details,
execution conditions, results and limitations.

If hardware access, queues or account availability prevent execution,
complete the simulator and workflow analysis and record hardware
execution as a deferred activity. Hardware access is not a condition for
considering the learning month complete.

### Month 3 certification milestone

**Target:** IBM's current learning badge/course titled *Use a quantum
computer today* (verify the current title and requirements before
enrolment).

The intended learning value is practical familiarity with Qiskit
components, circuits, execution and quantum computing workflows.

**Month 3 completion criteria**

-   Can explain why hardware results differ from ideal simulation.
-   Can identify basic sources of noise and decoherence.
-   Can explain the purpose of transpilation and circuit depth.
-   Has explored Qiskit Runtime and the roles of Sampler and Estimator.
-   Has completed a simulator/noisy-simulator comparison, and hardware
    comparison if access permits.
-   Has completed the badge, or recorded the remaining requirements.

## 7. Certification sequence and longer-term preparation

The agreed credential order is:

1.  **IBM Basics of Quantum Information** --- target December 2026 /
    January 2027.
2.  **IBM Use a Quantum Computer Today** --- target February / March
    2027.
3.  **IBM Certified Quantum Computation using Qiskit v2.X Developer --
    Associate** --- target approximately April--July 2027, subject to
    readiness.

The Associate certification preparation will continue beyond this
three-month plan. It should include the current official examination
objectives, including relevant Qiskit SDK, circuit construction,
execution, Qiskit Runtime, primitives, results analysis and OpenQASM 3
topics where specified by the current guide.

Before booking: - Check the current official exam guide. - Map each
objective to learning and project evidence. - Identify gaps. - Practise
implementation and interpretation, not only recall. - Schedule the exam
only when readiness is demonstrated.

Credentials should validate learning, not dictate the learning pace.

## 8. Practical project and repository strategy

Continue using the existing `NGogireddy/pythonlabs` repository.

Suggested project organisation (adapt to the existing repository
conventions rather than restructuring unnecessarily):

-   `week17_...` --- implementation-pattern reinforcement and operator
    practice.
-   `week18_...` --- quantum teleportation.
-   `week19_...` --- superdense coding.
-   `week20_...` --- CHSH experiment.
-   `week21_...` --- Deutsch-Jozsa.
-   `week22_...` --- Grover's algorithm.
-   `week23_...` --- QFT and Shor introduction.
-   `week24_...` onward --- hardware, noise and execution experiments.

These are illustrative folder labels, not mandatory weekly deadlines.
Use the repository's established naming conventions.

For each substantial project: - State the objective. - Explain the
relevant concept. - Include reproducible code and dependency
information. - Add tests and validation. - Explain results and
limitations. - Include a README with the project's purpose and how to
run it. - Commit when the work represents a meaningful milestone.

## 9. Progress tracking template

Use this template at the end of a week or milestone.

### Learning objective

What problem or capability was the focus?

### Conceptual understanding

What can I explain in my own words without relying on notes?

### Independent implementation

What did I build independently? Which parts required help or
documentation?

### Implementation patterns reinforced

Which APIs, matrix constructions, circuit patterns or testing techniques
did I use?

### Validation

What tests, expected results or comparisons demonstrate correctness?

### Remaining questions

What is unclear or needs further investigation?

### Evidence

Repository path, commit, notebook, test result or learning note.

### Next objective

What is the next meaningful problem to solve?

## 10. Monthly review questions

At the end of each month, review:

1.  Which objectives were completed?
2.  What can I now explain independently?
3.  What can I now implement independently?
4.  Which implementation patterns or APIs should be reinforced?
5.  What do the tests and experimental results demonstrate?
6.  Did I understand the limitations, not just the successful example?
7.  Was the pace sustainable?
8.  Does the next month's focus still support the three-year roadmap?

Do not mark a topic complete solely because a guided exercise ran
successfully. Distinguish between: - Introduced. - Practised with
guidance. - Independently implemented. - Independently explained and
validated.

## 11. Boundaries for this three-month plan

The following are deliberately not the primary focus yet:

-   Detailed enterprise hybrid architecture design.
-   Production-scale cloud integration.
-   Deep quantum error-correction theory.
-   Exhaustive coverage of all quantum algorithms.
-   Mandatory daily coding interview exercises.
-   Rushing the Associate certification examination.

These topics remain part of the three-year roadmap. The current priority
is stronger independent quantum software implementation and a realistic
understanding of quantum capabilities and hardware.

## 12. End-of-plan success criteria

By the end of February 2027, the learner should have:

-   Reinforced important Qiskit and NumPy implementation patterns.
-   Independently implemented at least one quantum information protocol.
-   Understood teleportation, superdense coding and CHSH at a practical
    level.
-   Independently implemented at least one selected quantum algorithm.
-   Developed a sound introductory understanding of Grover, QFT and
    Shor.
-   Explored noise, transpilation and hardware execution workflows.
-   Completed or made clearly documented progress towards the planned
    IBM credentials.
-   Added meaningful, tested project evidence to
    `NGogireddy/pythonlabs`.
-   Identified the next implementation and conceptual gaps for the
    March--July 2027 period.

**Guiding principle:** Build understanding, then demonstrate it through
independent implementation and evidence. Move forward when the
capability is sufficiently established, not merely when the calendar
says the week is over.
