# Scientific account

The task is to estimate every signed pair coefficient of a static Ising Hamiltonian from repeated experiments at one fixed total duration. Both circuits prepare the same product state. One circuit uses a global echo and two uniform readout axes. The other uses independent local Pauli bases and can cancel an unknown complex Ramsey visibility at each site.

| Question | Account |
| --- | --- |
| What evolution and controls are supplied? How do the moments identify a signed coupling? | [Model and exact reconstruction](model.md) |
| How many shots suffice, and why can a collective measurement require the same order? | [Sample complexity](sample-complexity.md) |
| What does local dephasing cost? How do pulse errors or extra diagonal interactions affect the guarantee? | [Noise and perturbations](noise.md) |
| How does the gate duration change the precision and number of shots needed to program a matching of independent ZZ angles? | [Calibrated parallel ZZ gates](calibrated-gates.md) |

The reconstruction covers arbitrary graphs with a known bound on the largest row Euclidean norm of the pair couplings. The sample guarantee uses maximum absolute coefficient error. The lower bound uses copies of one fixed-time output state and permits arbitrary joint readout. Unknown noncommuting terms, arbitrary state preparation and measurement errors, and adaptive coherent evolution require separate models.
