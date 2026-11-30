# Verification

The verifier needs Python 3 and NumPy. Run it from the repository root.

```bash
python3 verification/verify.py
```

## Exact checks

- **Signed reconstruction.** A dense four-qubit Hamiltonian has six nonzero couplings of both signs and four unequal longitudinal fields. The script evolves the full state and estimates coupling values from the resulting Pauli expectation values.
- **Echo and global readout.** The script applies both global spin flips and checks the echoed state against evolution with zero fields. It then reconstructs the signed couplings from two globally uniform measurement bases. A local spin flip changes several coupling signs while preserving the entire global $X$-basis outcome distribution. The tilted bases distinguish these instances.
- **Local visibility.** Independent longitudinal channels with unequal visibility and phase multiply the two relevant coherences by the same site-specific complex number, which cancels in the local ratio. The smallest visibility in this example is 0.2.
- **Collective-readout converse.** The script compares the analytic root fidelity for each pair of opposite-sign, dephased two-qubit states with a direct density-matrix calculation. It covers three angles and five visibility values, including 0 and 1.
- **Inverse branch.** Two-qubit instances test both signs at the largest angle permitted by the row-norm guarantee, as well as zero coupling. Their longitudinal fields drive accumulated phases beyond a single turn.

## Shot simulation

With a fixed seed, the script samples complete measurement outcomes from Born probabilities for each circuit. The local protocol uses independently chosen Pauli bases and importance-weighted estimators. The global protocol splits its shot budget evenly between the two tilted bases and estimates one- and two-site moments. Each protocol uses 32,768 simulated device shots. The script prints the maximum error over the six couplings and checks it against a 0.12 tolerance. The shot guarantee and its assumptions are stated in the [scientific account](../science/README.md).
