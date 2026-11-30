# Single-Time Ising Calibration

**Can one evolution duration reveal the signs and strengths of every coupling in a dense Ising processor?** Prepare all qubits in the plus state, evolve under the native Ising interaction, and retain the individual outcomes from local measurements. A ratio of one- and two-qubit expectations isolates each signed coupling. The same dataset covers every possible pair.

Let $\sigma$ bound the Euclidean norm of every coupling row. At duration $t=1/(4\sigma)$, all couplings can be estimated to maximum absolute error $\epsilon$ with failure probability $\delta$ using

```math
N=\Theta\!\left(\frac{\sigma^2}{\epsilon^2}\log\frac{n}{\delta}\right)
```

shots in the fixed-time product-input model. The lower bound allows collective measurements of the specified output copies. The upper bound uses two globally uniform measurement settings with a global echo, or independent local Pauli bases with no echo.

| Result | What it gives |
| --- | --- |
| [Exact finite-time inversion](science/model.md) | Signed couplings on an unknown graph, including dense graphs, with arbitrary static longitudinal fields. |
| [Matching simultaneous shot cost](science/sample-complexity.md) | The dependence on inverse precision, system size and confidence for copies prepared at the prescribed duration. |
| [Visibility and control errors](science/noise.md) | Exact cancellation of a common local complex visibility in the no-echo readout, a matching visibility penalty for local longitudinal dephasing, and explicit perturbation bounds. |

## Run the global protocol

1. Supply a positive row-norm bound and set the total free-evolution duration to $t=1/(4\sigma)$. Prepare all $n$ qubits in the plus state on every shot.
2. Evolve for two equal intervals with a global $X$ pulse between them and a final $X$ pulse to restore the frame. For static Ising dynamics the echo cancels the longitudinal fields exactly and preserves the two-qubit interactions.
3. Measure every site along $A_+=(X+Y+Z)/\sqrt{3}$ or $A_-=(X+Y-Z)/\sqrt{3}$. Keep the basis label and every site’s outcome. Compute the single-site means and the difference of the two-site correlations across settings, then apply the pairwise arctangent in the [reconstruction formula](science/model.md).

Each shot uses $O(n)$ local state preparations, pulses and readouts, and total native evolution time $t$. The global basis rotations act in parallel. Keeping the full coupling matrix costs $O(n^2)$ classical output entries. The guarantee assumes repeatable, pairwise diagonal dynamics and calibrated readout axes. The [noise account](science/noise.md) quantifies the consequences of specific departures from that model.

## Program parallel ZZ gates

The same fixed-time data can program independent angles on a matching of native Ising couplings. With [Quantum-Refocusing-Pulse-Cost](https://github.com/GoGoKo699/Quantum-Refocusing-Pulse-Cost), we relate the number of calibration shots to the time available for the gate layer. For fixed small target angles and fixed confidence, increasing the gate duration enough to cancel first-order calibration error changes the optimal shot count from order $r^2/\varepsilon^2$ to order $r/\varepsilon$ for $r$ pairs and global half-diamond tolerance $\varepsilon$.

See the [calibrated-gate result](science/calibrated-gates.md) for the time regimes and how the shot count follows from the shared measurement record.

## Read and reproduce

| Goal | Route |
| --- | --- |
| Follow the model, reconstruction and proofs | [Scientific account](science/README.md) |
| Study the quantum-information background and the result | [Learning map](learning/MILESTONES.md) · [Educational anchor](learning/WATROUS_BRIDGE.md) |
| Compare the method with calibration and Hamiltonian-learning literature | [Related work](references/RELATED_WORK.md) |
| Run the finite checks | [Verification guide](verification/README.md) |

```bash
python3 verification/verify.py
```

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
