# From Watrous to single-time Ising calibration

A processor prepares all its qubits in the same product state and lets an unknown static Ising Hamiltonian act for a chosen duration. The goal is to recover each signed pair coupling, including zero couplings, from repeated measurements at that duration. The [project understanding map](MILESTONES.md) follows the experiment, the inverse, and the shot-count comparison in that order.

The educational anchor is **John Watrous, _The Theory of Quantum Information_**, Cambridge University Press, 2018. The readings below refer to the author's prepublication manuscript with front matter dated January 2018. The author gives April 2018 as the publication date of the book. [Author's manuscript page](https://cs.uwaterloo.ca/~watrous/TQI/) · [Manuscript front matter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf) · [Publisher's front matter](https://assets.cambridge.org/97811071/80567/frontmatter/9781107180567_frontmatter.pdf)

## Targeted readings

| Reading | Project use | Stops |
| --- | --- | --- |
| [§1.1.2, Linear operators](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Place single-qubit operators on a tensor register and track simultaneous diagonalization. | M01–M05 |
| [§§1.2.2–1.2.3, Probability theory and semidefinite programming](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Read the probability and matrix-optimization notation used in the concentration and decision arguments. | M09, M19–M24 |
| [§§2.1.1–2.1.3, Registers and states](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Represent the fresh product preparation, the evolving state, and its one- and two-site expectations. | M01–M06 |
| [§§2.2.1–2.2.3, Quantum channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Describe unitary conjugation, basis changes, and the local damping model. | M05–M07, M17, M25 |
| [§§2.3.1–2.3.2, Measurements](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Translate projective measurement operators into outcome probabilities and expectation estimates. | M03–M04, M18–M19 |
| [§3.1, Quantum state discrimination](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Use the Holevo–Helstrom theorem for one pair, then the state-discrimination dual for a whole sign string. | M10, M22–M24 |
| [§3.2, The fidelity function](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Convert repeated noisy states' fidelity into a bound on their discrimination error. | M11, M26 |
| [§3.3.2, The completely bounded trace norm](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Compare the implemented and target gate layers on arbitrary inputs, allowing a reference, and add pairwise channel errors. | M30 |

Watrous supplies states, measurements, channels, and the distinguishability tools. The [model](../science/model.md) supplies the Ramsey identities and the exact inverse. The [sample-complexity proof](../science/sample-complexity.md) develops the product decision bound and concentration argument for this experiment. The [noise analysis](../science/noise.md) states which channel properties preserve the ratio and which perturbations only admit error bounds.

## Notation for the experiment

| Book notation or notion | Here | Role |
| --- | --- | --- |
| A register with state space $\mathcal X$ | $(\mathbb C^2)^{\otimes n}$ | The register reset at the beginning of a shot |
| A vector $u$ and pure state $uu^*$ | $\lvert\psi\rangle$ and $\lvert\psi\rangle\langle\psi\rvert$ | The same state in Dirac notation |
| A unitary channel $\Phi$ | $\rho\mapsto U_t\rho U_t^\dagger$ where $U_t=e^{-itH}$ | One native evolution with $\hbar=1$ |
| A measurement whose effects sum to identity | The two effects $(I\pm A)/2$ for an axis $A$ with eigenvalues $\pm1$ | A labelled outcome of a local readout |
| Trace distance and fidelity | $\tfrac12\lVert\rho-\eta\rVert_1$ and $\lVert\sqrt{\rho}\sqrt{\eta}\rVert_1$ | Distance and unsquared fidelity in the converse |
| An ensemble with known prior probabilities | Independent equal priors on the hidden pair signs | A family on which entrywise recovery implies a state-discrimination task |

## One coupling through both circuits

Consider two qubits with Hamiltonian
```math
H=h_1Z_1+h_2Z_2+J_{12}Z_1Z_2 .
```

Prepare $|+\rangle^{\otimes2}$. The four computational-basis amplitudes have equal magnitude. The phase obtained by flipping the first bit depends on $h_1+J_{12}z_2$, where $z_2$ is the second bit's $Z$ eigenvalue. Averaging the phase over $z_2$ yields the one-site coherence $r_1$ below. Weighting the phase by $z_2$ yields the mixed expectation $s_{12}$.
```math
r_1=\langle X_1+iY_1\rangle=e^{2ith_1}\cos(2tJ_{12}),
\qquad
s_{12}=\langle(X_1+iY_1)Z_2\rangle=i e^{2ith_1}\sin(2tJ_{12}).
```
The ratio $s_{12}/r_1$ has imaginary part $\tan(2tJ_{12})$. For $J_{12}=-1/2$ and $t=1/2$ it is $-\tan(1/2)$, which yields $-1/2$ after applying the inverse on the principal branch. The result is independent of the two local fields. In a larger register each other spectator contributes the same cosine to the numerator and denominator. The [forward calculation](../science/model.md) gives that factorization.

For the global-control route, insert a global $X$ between the two free intervals of duration $t/2$ and restore the frame with a final global $X$. Static one-site fields reverse sign and the $ZZ$ term does not. In the echoed output the global spin flip is a symmetry, so $\langle Y_i\rangle$, $\langle Z_i\rangle$ and $\langle X_iZ_j\rangle$ vanish. Define site averages $m_{+,i}=\langle A_{+,i}\rangle$ and pair averages $C_{\pm,ij}=\langle A_{\pm,i}A_{\pm,j}\rangle$, with
```math
A_\pm=\frac{X+Y\pm Z}{\sqrt3}.
```
On this output $r_i=\sqrt{3}m_{+,i}$ is real, and expanding the products gives
```math
\frac32(C_{+,ij}-C_{-,ij})
=\langle Y_iZ_j+Z_iY_j\rangle
=(r_i+r_j)\tan(2tJ_{ij}).
```
In the two-qubit example both $r_i$ equal $\cos(1/2)$ and the scaled difference is $-2\sin(1/2)$. The same signed inverse follows. Measuring one uniform axis per shot still requires an outcome identified with each qubit. Uniform $X$ readout by itself cannot distinguish $J_{12}$ from $-J_{12}$ on these two qubits, since $X_1$ changes the sign of $Z_1Z_2$ while preserving the preparation and both $X$ outcomes. [Model and controls](../science/model.md) · [Sign ambiguity](../science/model.md#sign-ambiguity-under-global-x-readout)

## From observable means to a coupling guarantee

In the echo-free circuit, suppose each local basis is chosen uniformly among $X$, $Y$ and $Z$. The event that site $i$ measures $Y$ and site $j$ measures $Z$ has probability $1/9$. Multiply the pair outcome by 9 on this event and use 0 on other shots. The estimator then has mean $\langle Y_iZ_j\rangle$ and is bounded in magnitude by 9. The same recorded shot typically contributes to many estimators. A run that selects one global axis gives all pair products for that setting without the local basis-match weights.

Selecting $t=1/(4\sigma)$ controls all edge phases and the sum of their squares on every row. The resulting visibility lower bound makes denominator perturbation controllable. The arctangent converts a ratio error to an angle error, and the scale $1/(2t)$ converts the latter to a coupling error. This step explains why estimating each expectation to accuracy proportional to $t\epsilon$ is sufficient. Simultaneous concentration then costs logarithmically many shots in $n/\delta$ at fixed $t\epsilon$. All couplings are reported, so the classical output itself has quadratic size. [Sampling and resources](../science/sample-complexity.md)

## From one pair to the collective lower bound

Watrous's binary discrimination formula applies directly to choosing $+2\epsilon$ versus $-2\epsilon$ on a single edge. The overlap of the pure output alternatives has magnitude $\cos(4t\epsilon)$ in the theorem regime. The project compares complete vectors of independent signs on disjoint pairs. The key step is to tensor a feasible positive dual operator for one optimal binary decision and use it to upper-bound whole-string success for any joint measurement. Product binary decisions attain that bound for the family.

With a fixed local dephasing factor the alternatives are mixed. Watrous's unsquared fidelity multiplies over independent copies, and its relation to trace distance bounds the error attainable with collective readout. The project evaluates the noisy pair fidelity and applies the same product decision argument to recover the visibility dependence. This comparison counts copies of the specified fixed-time states. Changing the interrogation time, the preparation class, or the coherent processing before readout changes the access model. [Collective-readout converse](../science/sample-complexity.md) · [Visibility comparison](../science/noise.md)

## From calibration to gate error

Use the calibrated couplings to choose a gate schedule for disjoint target pairs. The output is now a unitary channel acting on arbitrary data. The diamond norm permits an input entangled with a reference. Apply the triangle inequality to a telescoping sum that replaces the implemented pair channels by ideal ones, one at a time. The sum of pair channel errors then bounds the global channel error. When an error is quadratic in a coupling estimate instead of linear, the same $N$-shot dataset gives a contribution of order $1/N$ per pair rather than $1/\sqrt N$. The [calibrated-gate analysis](../science/calibrated-gates.md) establishes when the allotted gate duration permits this change.
