from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_state_city
from qiskit.quantum_info import DensityMatrix
from qiskit.visualization import plot_state_qsphere
from bell_states import prepare_bell_state
import matplotlib.pyplot as plt
import numpy as np


phi_plus = prepare_bell_state("phi_plus")
phi_minus = prepare_bell_state("phi_minus")

rho_phi_plus = DensityMatrix(phi_plus)
print("Density matrix of phi_plus:")
print(rho_phi_plus.data)
print("Trace:", np.trace(rho_phi_plus.data))
print("Eigenvalues:", np.linalg.eigvalsh(rho_phi_plus.data))
assert np.allclose(rho_phi_plus.data, rho_phi_plus.data.conj().T)
assert rho_phi_plus.is_valid()
assert np.isclose(np.trace(rho_phi_plus.data), 1)
assert np.all(np.linalg.eigvalsh(rho_phi_plus.data) >= -1e-10)

rho_phi_minus = DensityMatrix(phi_minus)
print("Density matrix of phi_minus:")
print(rho_phi_minus.data)

for name in ("phi_plus", "phi_minus"):
    state = Statevector.from_instruction(prepare_bell_state(name))

    print(f"\n{name}")
    plot_state_city(state)
    plt.show()


for name in ("phi_plus", "phi_minus", "psi_plus", "psi_minus"):
    state = Statevector.from_instruction(prepare_bell_state(name))

    print(f"\n{name}")
    plot_state_qsphere(state)
    plt.show()


"""
DAY 6 - Learning notes

1. STATE-CITY PLOT AND DENSITY MATRIX

- plot_state_city() visualises the density matrix of a quantum state.
- A density matrix for a pure state is constructed using:
      rho = |psi><psi|

- The diagonal elements represent computational-basis measurement probabilities.
- The off-diagonal elements represent coherence between basis-state components.
- The real and imaginary parts of the density matrix are displayed separately.

2. COMPARING PHI_PLUS AND PHI_MINUS

Phi-plus:
    1/sqrt(2) (|00> + |11>)

Phi-minus:
    1/sqrt(2) (|00> - |11>)

Observations:
- Both states have identical diagonal elements.
- The probabilities of measuring 00 and 11 are 0.5 each.
- The off-diagonal elements change sign between the two states.
- Positive off-diagonal elements in phi_plus represent positive
  coherence between |00> and |11>.
- Negative off-diagonal elements in phi_minus represent the
  relative phase difference between |00> and |11>.

Therefore, both states have identical computational-basis
measurement probabilities, but different relative phases.

3. Q-SPHERE VISUALISATION

- plot_state_qsphere() represents the basis-state components
  of a quantum state.
- The positions represent the computational-basis states.
- Marker sizes represent the probabilities of those basis states.
- Colours represent the phases of the corresponding amplitudes.

Comparing phi_plus and phi_minus:
- Both have markers at the same positions and with the same sizes.
- In phi_plus, both components have phase 0.
- In phi_minus, |00> has phase 0 and |11> has phase pi.
- The colour difference makes the relative phase visible.

Comparing psi_plus and psi_minus:
- Both have markers at the same basis-state positions: |01> and |10>.
- Both have equal marker sizes because their measurement
  probabilities are 0.5 each.
- Their relative phases differ, which is represented by different
  colours in the Q-sphere.

Note: The exact phase colours depend on the Q-sphere colour mapping.
A global phase does not change the physical quantum state.

4. KEY LEARNINGS

- Amplitude magnitude determines measurement probability.
- Relative phase affects interference when quantum gates are applied.
- Density-matrix diagonal elements show probabilities.
- Density-matrix off-diagonal elements show coherence.
- Q-sphere helps visualise basis states, probabilities and phases.
- Different quantum states can have identical measurement
  probabilities in one basis but different relative phases.

5. DENSITY MATRIX VALIDATION

A valid density matrix must satisfy:

- Hermitian:
      rho = rho.conj().T

- Trace equal to 1:
      np.trace(rho) = 1

- Positive semidefinite:
      All eigenvalues must be non-negative.

For numerical calculations, a small floating-point tolerance
should be allowed when checking eigenvalues.

Qiskit DensityMatrix.is_valid() provides a built-in validity check.
"""