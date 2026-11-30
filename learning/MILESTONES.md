# Project understanding map

The route has 12 background milestones and 18 project milestones. The background starts with a signed measurement on one qubit and ends with the fixed-time calibration task. The project milestones follow a single coupling from its measured signature to the dense-matrix estimator, its optimal shot count, and the limits of its noise guarantees.

Read each milestone as **Revise → Learn → Test**. The Test prompt gives a way to check the understanding target against the linked science. [The Watrous bridge](WATROUS_BRIDGE.md) identifies the relevant sections of the book and develops the links to the project proofs.

| Phase | Stops | Connection |
| --- | --- | --- |
| Background | [M01](#m01-signed-pauli-observables) to [M05](#m05-commuting-time-evolution) | Single-qubit conventions, registers, and the phase evolution of a computational string |
| Background | [M06](#m06-complex-coherence) to [M12](#m12-the-calibration-task) | Ramsey controls, row norms, state copies, and the all-edge learning task |
| Project | [M13](#m13-the-unconditioned-ramsey-mean) to [M18](#m18-two-uniform-readout-axes) | Exact signed recovery using either local basis choices or two global settings |
| Project | [M19](#m19-a-common-measurement-record) to [M24](#m24-the-matching-shot-law) | Experimental resources, concentration, and the collective-readout converse |
| Project | [M25](#m25-local-visibility-cancellation) to [M30](#m30-the-complete-calibration-argument) | Dephasing, controlled deviations, reproducibility, and calibrated gate synthesis |

## Background and preliminaries

### M01 Signed Pauli observables

**Question**  
How do $X$, $Y$, and $Z$ give three different measurements with outcomes −1 and +1?

**Revise**  
Identify the two computational-basis vectors and the meaning of an eigenvalue.

**Learn**  
$Z$ reads the basis label. $X$ and $Y$ read different directions of the relative phase between those basis states. The convention $Y|0\rangle=i|1\rangle$ will determine the sign of the recovered coupling.

**Test**  
Which expectation distinguishes $(|0\rangle+i|1\rangle)/\sqrt2$ from $(|0\rangle-i|1\rangle)/\sqrt2$, and how?

[Watrous §§2.1.2 and 2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Model](../science/model.md)

### M02 Product preparation and interaction

**Question**  
What does it mean to prepare all qubits in $|+\rangle$ before an interacting evolution?

**Revise**  
Use the $+1$ eigenspace of $X$ from M01.

**Learn**  
The preparation $|+\rangle^{\otimes n}$ gives each computational string equal amplitude. A diagonal interaction can change the phase of each string without changing its weight. The resulting state can have correlations even though preparation needed only single-qubit gates.

**Test**  
For a two-qubit $ZZ$ interaction, group the four computational strings by their interaction energies.

[Watrous §§2.1.1–2.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Model](../science/model.md)

### M03 Local expectations of a joint state

**Question**  
How can the same joint state give both one-site means and two-site correlations?

**Revise**  
Separate a tensor-product input from its potentially correlated output as in M02.

**Learn**  
A local expectation inserts identity on all unobserved sites. A product such as $Y_iZ_j$ instead reads a signed relation between the phase quadrature at $i$ and the basis label at $j$. It can be nonzero even when $\langle Y_i\rangle$ and $\langle Z_j\rangle$ vanish individually.

**Test**  
Write the observable for $\langle Y_1Z_3\rangle$ on a three-qubit register and identify the role of qubit 2.

[Watrous §§2.1.3 and 2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Model](../science/model.md)

### M04 Product measurement outcomes

**Question**  
How does one recorded shot contribute to a two-site expectation?

**Revise**  
Use the tensor placement from M03 and the sign outcomes from M01.

**Learn**  
Site-resolved projective measurements of chosen local axes give one sign per site. In a run that measures $Y$ at $i$ and $Z$ at $j$, the product of their two signs has mean $\langle Y_iZ_j\rangle$. One shot can contribute to many pair estimates.

**Test**  
Why does replacing the mean of the product by the product of the two means discard useful information?

[Watrous §§2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Sample complexity](../science/sample-complexity.md)

### M05 Commuting time evolution

**Question**  
Why can the energies of individual terms be added before exponentiation?

**Revise**  
Use the computational strings and signs from M01–M02.

**Learn**  
Every $Z_i$ and $Z_iZ_j$ is diagonal in the same basis. A string $z$ accumulates phase from the sum of its fields and pair energies. Flipping only $z_i$ leaves every Hamiltonian term that avoids $i$ unchanged.

**Test**  
For three qubits, find the energy difference associated with flipping qubit 1 and identify the terms that cancel.

[Watrous §§2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Model](../science/model.md)

### M06 Complex coherence

**Question**  
How does the complex number $\langle X_i\rangle+i\langle Y_i\rangle$ represent a Ramsey measurement?

**Revise**  
Recall the two phase quadratures from M01 and the local observable convention from M03.

**Learn**  
$X+iY=2|0\rangle\langle1|$ pairs two amplitudes whose strings differ at the probe site. After diagonal evolution the measured complex mean tracks relative phase, and its magnitude records how much remains after averaging all spectator labels.

**Test**  
Calculate the complex mean of a single $|+\rangle$ after evolving under $hZ$ for time $t$.

[Watrous §§2.1.2 and 2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Model](../science/model.md)

### M07 Controls and measurement frames

**Question**  
How can fixed single-qubit rotations change the frame of an experiment?

**Revise**  
Recall the Pauli axes from M01 and the phase accumulation from M05–M06.

**Learn**  
A unitary before a computational-basis measurement realizes a rotated measurement axis. A global $X$ layer changes the signs of individual $Z_i$ terms in the toggling frame. A pair operator $Z_iZ_j$ receives two sign changes and keeps its sign.

**Test**  
Which of $Z_1$, $Z_1Z_2$, and $Z_1Z_2Z_3$ change sign under conjugation by $X^{\otimes n}$?

[Watrous §§2.2.2 and 2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Model](../science/model.md)

### M08 Row strength and dense graphs

**Question**  
How can a dense coupling graph have a bounded scale for each probe?

**Revise**  
Use the couplings incident to the flipped site in M05.

**Learn**  
For probe $i$, the bound uses $\sqrt{\sum_{j\ne i}J_{ij}^2}$, the Euclidean norm of one coupling row. The promised $\sigma$ simultaneously bounds the row norms. This permits many individually small couplings per row, since the squares are summed.

**Test**  
If every nonzero edge incident to a vertex has magnitude $g/\sqrt d$ and there are $d$ such edges, how do the row Euclidean norm and the sum of absolute values scale?

[Row-strength assumptions](../science/model.md)

### M09 Repetitions and bounded estimates

**Question**  
Which independence assumption is needed to estimate many expectations from repeated device runs?

**Revise**  
Use M04 to identify a bounded signed quantity computed within a shot.

**Learn**  
Measurements within one register may be correlated. Repeated preparations and readouts yield independent records under the stated model. Concentration applies across the records for each selected observable, then a union bound combines the confidence statements for all observables.

**Test**  
Suppose 100 pair estimates use the same shots and each can fail with probability at most $p$. What can be asserted about the probability that any pair estimate fails?

[Watrous §1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) · [Sample complexity](../science/sample-complexity.md)

### M10 Binary state discrimination

**Question**  
What limits the best measurement for deciding which coupling sign was used?

**Revise**  
Use the alternatives represented by different interaction phases in M02.

**Learn**  
Two equally likely hypotheses correspond to two density operators. The Holevo–Helstrom theorem gives the best decision probability from their trace distance, allowing any measurement. For pure alternatives, the magnitude of their overlap determines that distance.

**Test**  
What are the best guessing probabilities for identical states and for orthogonal states?

[Watrous §3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Sample complexity](../science/sample-complexity.md)

### M11 Fidelity of noisy states

**Question**  
How can the similarity of mixed states constrain discrimination after many copies?

**Revise**  
Connect the pure-state overlap and optimal distinguishability from M10.

**Learn**  
Watrous defines fidelity as the trace norm of $\sqrt{\rho}\sqrt{\eta}$. It equals the magnitude of a pure-state overlap and multiplies on tensor products. Its inequalities with trace distance give a lower bound on error even when the states are mixed.

**Test**  
If the fidelity of one pair of alternatives is $f$, what is the fidelity of their $N$ independent copies?

[Watrous §3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Noise and robustness](../science/noise.md)

### M12 The calibration task

**Question**  
Which inputs, controls, and outputs define the claim about fixed-time Ising learning?

**Revise**  
Combine the model from M02–M08, repeated records from M09, and readout permissions from M10–M11.

**Learn**  
Each shot starts in the same product state and has one selected total native duration. The reconstruction returns a signed coefficient for every unordered pair to a joint maximum-error target. The row bound sets the duration, while the lower bound permits collective measurement on the resulting state copies.

**Test**  
Which part of the task changes when an experiment can coherently concatenate several evolutions before each readout?

[Model](../science/model.md) · [Sample complexity](../science/sample-complexity.md)

## Narrative and innovation

### M13 The unconditioned Ramsey mean

**Question**  
Where does the product of cosines in the Ramsey visibility come from?

**Revise**  
Use the flip-energy calculation from M05 and the complex Ramsey observable from M06.

**Learn**  
The spectators contribute signed phases to a bit-flip coherence. Their equal-weight computational labels let the coherence sum factor into one average per spectator. Each average is a cosine. The probe's unknown local field appears as a common unit-modulus phase.

**Test**  
If probe 1 interacts only with sites 2 and 3, write its unconditioned Ramsey mean in terms of the two couplings and its field.

[Model](../science/model.md)

### M14 The spectator-weighted Ramsey mean

**Question**  
What changes when the measurement retains the label of one spectator?

**Revise**  
Recall the product of local means in the forward expression from M13 and the measured pair observable from M03–M04.

**Learn**  
In $s_{ij}=\langle(X_i+iY_i)Z_j\rangle$, the extra sign weights the two values of $z_j$ oppositely. The cosine of that edge is replaced by $i\sin(2tJ_{ij})$. All the other spectator factors remain.

**Test**  
What happens to $s_{ij}$ if $J_{ij}=0$ while other couplings of $i$ stay nonzero?

[Model](../science/model.md)

### M15 Exact signed inversion

**Question**  
How does dividing two observed coherences isolate one coupling?

**Revise**  
Compare the formulas for the unconditioned and label-conditioned means in M13–M14.

**Learn**  
The ratio $s_{ij}/r_i$ removes the local field and all spectator factors other than the one for $j$. It equals $i\tan(2tJ_{ij})$. On the selected branch the arctangent gives a signed coefficient directly.

**Test**  
For a negative coupling within the branch, which sign does the imaginary part of the ratio have?

[Model](../science/model.md)

### M16 Choosing the interrogation time

**Question**  
Why does a row norm control both branch selection and conditioning?

**Revise**  
Use the Euclidean row bound from M08 and the cosine product from M13.

**Learn**  
At $t=1/(4\sigma)$ all edge angles $2tJ_{ij}$ lie in $[-1/2,1/2]$. A bound on $\log\cos x$ turns the sum of squared edge angles into a constant lower bound on the product. This protects the denominator uniformly over the graph.

**Test**  
For $d$ increasing while $J_{ij}=g/\sqrt d$ on the row, what mechanism keeps the visibility from disappearing?

[Model](../science/model.md) · [Sample complexity](../science/sample-complexity.md)

### M17 Global echo symmetry

**Question**  
Why can two native half-evolutions remove arbitrary static fields exactly?

**Revise**  
Combine commutativity from M05 with the global-frame sign rule in M07.

**Learn**  
A global $X$ pulse between equal halves reverses the field term in the second half. A final $X$ restores the frame. The ideal evolution keeps the entire pair-interaction phase, and the final state is invariant under conjugation by $X^{\otimes n}$.

**Test**  
Which of $\langle Y_i\rangle$, $\langle X_i\rangle$, and $\langle X_iZ_j\rangle$ must vanish by that symmetry?

[Model](../science/model.md)

### M18 Two uniform readout axes

**Question**  
How do $A_\pm=(X+Y\pm Z)/\sqrt3$ reveal all signed couplings with only global rotations?

**Revise**  
Use the symmetry from M17 and the pair signal from M14–M15.

**Learn**  
The one-site mean along $A_+$ yields $r_i/\sqrt3$ in the echoed state. Subtracting the two measured pair correlations isolates $\langle Y_iZ_j+Z_iY_j\rangle$ up to a known factor. Dividing by $r_i+r_j$ gives the edge tangent. Site-resolved outcomes identify which signs belong to which pair.

**Test**  
Which terms cancel when subtracting the $A_-A_-$ correlator from the $A_+A_+$ correlator, and which of the remaining terms vanish by symmetry?

[Model](../science/model.md)

### M19 A common measurement record

**Question**  
How do either of the measurement routes estimate all needed expectations from shared shots?

**Revise**  
Use the product-of-outcomes rule from M04 and the two global settings from M18.

**Learn**  
The echo-free route retains the independently chosen $X,Y,Z$ basis labels and rescales each matching one- or two-site record by the inverse selection probability. The global route retains the label of the uniform axis used for the entire run. Both share a record across all pairs.

**Test**  
When each site independently chooses one of three Pauli bases, what factor makes the selected $Y_iZ_j$ outcome product unbiased?

[Sample complexity](../science/sample-complexity.md) · [Model](../science/model.md)

### M20 Concentration through the inverse

**Question**  
How precise must the measured expectations be to reach a specified coupling error?

**Revise**  
Use the simultaneous concentration logic from M09, the weights from M19, and the protected denominator from M16.

**Learn**  
Bounded record weights control each empirical mean. A ratio perturbation bound controls the estimated tangent once both the numerator and denominator are accurate. The arctangent is Lipschitz, and converting its angle to a coupling incurs the factor $1/(2t)$.

**Test**  
At fixed visibility, why must a target coupling accuracy $\epsilon$ correspond to expectation accuracy of order $t\epsilon$?

[Sample complexity](../science/sample-complexity.md)

### M21 Device time and classical output

**Question**  
Which costs remain when the shot count is only logarithmic in the number of qubits at fixed precision and row bound?

**Revise**  
Combine M12, M18, and M20 to identify what one shot does and what the estimator returns.

**Learn**  
Each shot prepares and measures $n$ qubits and runs native evolution for total time $t$. A straightforward classical reduction updates pair statistics from each record. Writing the dense coefficient matrix alone costs quadratic output size. These resources are separate from the number of shots.

**Test**  
If $N$ shots are used, give the native evolution time and explain where the quadratic output cost enters.

[Sample complexity](../science/sample-complexity.md)

### M22 Disjoint edges as a hard family

**Question**  
Why is a sparse family enough to prove a worst-case bound for a class that includes dense graphs?

**Revise**  
Use the maximum-error criterion from M12 and binary discrimination from M10.

**Learn**  
Choose $\lfloor n/2\rfloor$ independent signs on disjoint edges, each with magnitude $2\epsilon$. This family obeys the row promise in the theorem regime. A successful entrywise estimate must decode the entire sign string, and the single-edge output alternatives are close at the prescribed time.

**Test**  
Why does a uniform guarantee over the full class apply to the disjoint-edge family?

[Sample complexity](../science/sample-complexity.md)

### M23 Collective readout of independent signs

**Question**  
Why can a collective measurement on the hard family do no better than the product of optimal pair decisions for whole-string success?

**Revise**  
Combine the optimal binary measurement in M10 and the independent pair-state structure in M22.

**Learn**  
The dual optimization for one pair gives a positive operator that dominates both prior-weighted alternatives. Its tensor product dominates every prior-weighted string state. The tensor bound on success is attained by applying the optimal binary decision to each pair.

**Test**  
Why does positivity matter when converting a single-pair dual bound into a bound for the tensor products?

[Watrous §1.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) · [Watrous §3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Sample complexity](../science/sample-complexity.md)

### M24 The matching shot law

**Question**  
Where does the factor $\log(n/\delta)$ enter the lower bound?

**Revise**  
Use the close pair alternatives in M22 and the multiplicative success bound in M23.

**Learn**  
A constant per-pair error makes exact recovery of a long string improbable. The per-pair error must fall to order $\delta/n$. Its decay in the number of fixed-time copies is controlled by the single-pair overlap, whose logarithm scales as $(t\epsilon)^2$. This matches the simultaneous concentration scale.

**Test**  
Why would a one-pair lower bound alone miss the dependence on system size?

[Sample complexity](../science/sample-complexity.md)

### M25 Local visibility cancellation

**Question**  
Which unknown local channel factors leave the ratio in M15 unchanged?

**Revise**  
Identify the common probe factors removed in M15 and the lower visibility needed in M16.

**Learn**  
A local longitudinal channel can multiply the transverse coherence at $i$ by an unknown complex scalar while keeping the $Z$ label at $j$ fixed. Both moments receive the same multiplier. A positive lower bound on its magnitude makes the inversion stable, with the square of its inverse entering the shot upper bound.

**Test**  
If a channel instead attenuates $Z_j$, which of the two moments is directly affected by that attenuation?

[Watrous §§2.2.1–2.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Noise and robustness](../science/noise.md)

### M26 The visibility price in the converse

**Question**  
How does local phase damping change the difficulty of the hard sign family?

**Revise**  
Use the mixed-state fidelity from M11 and the disjoint-edge sign reduction from M22–M24.

**Learn**  
Under longitudinal dephasing, some pair-state blocks carry identical information under either sign. The blocks that retain sign sensitivity have weakened transverse coherence. The fidelity calculation and the tensor success bound quantify the extra copies needed as the visibility floor decreases.

**Test**  
Why is an unknown but nonzero visibility factor removable algebraically while its small magnitude still increases the number of shots?

[Watrous §§3.1–3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Noise and robustness](../science/noise.md)

### M27 Unmodeled interaction terms

**Question**  
Can a diagonal many-body term survive the ratio cancellation and bias pair inference?

**Revise**  
Review the factorization in M13–M14 and which Hamiltonian terms defined the model in M12.

**Learn**  
A term involving the probe and several spectator labels can tie together factors that were independent in the pairwise formula. The two Ramsey means can then change differently. A quantitative robustness bound compares changes in the measured moments with the protected denominator and the intended edge accuracy.

**Test**  
How does an extra $Z_iZ_jZ_k$ energy term change the spectator dependence of the phase at $i$?

[Model](../science/model.md) · [Noise and robustness](../science/noise.md)

### M28 Imperfect controls and readout

**Question**  
How do timing and measurement errors affect which recovery guarantee applies?

**Revise**  
Use the echo identity from M17, the axis subtraction from M18, and the noise model from M25.

**Learn**  
The exact echoed formula depends on equal halves and the specified analysis axes. A pulse error or a noncommuting drift may alter the measured numerator independently of the denominator. An error budget bounds those observable shifts, which act as systematic errors in the inverse.

**Test**  
Which two effects would you quantify before using the global-axis formula with finite-duration controls on a particular device?

[Noise and robustness](../science/noise.md)

### M29 Reproducing an end-to-end example

**Question**  
What evidence does a finite example provide for the reconstruction?

**Revise**  
Trace the circuit and estimator from M13–M21.

**Learn**  
A small full-state instance checks phases, signs, and the echoed axis identities with independently calculated expectations. A finite-count run probes the statistical implementation. The scale in $n$, the collective converse, and the model limitations come from the proofs.

**Test**  
In a reference simulation with both positive and negative couplings and nonzero fields, which observations would flag an incorrect sign convention?

[Model](../science/model.md) · [Verification](../verification/README.md)

### M30 The complete calibration argument

**Question**  
When does fixed-time Ramsey calibration give a practically and statistically justified coupling matrix?

**Revise**  
Bring together the exact inverse from M15 or M18, the cost and converse from M19–M24, and the scope checks from M25–M29.

**Learn**  
The row bound gives a stable duration for arbitrary coupling density. The two measurement routes extract edge signs from one duration by controlling the treatment of local fields. Independent shots attain the fixed-copy lower-bound order, with resources and noise conditions specified for each route.

For a parallel gate layer, the output guarantee changes to global half-diamond error. A sign schedule transfers each coupling error to a gate-angle error. A first-order robust schedule makes the transfer quadratic and needs a longer gate duration.

**Test**  
For a register with global rotations and site-resolved outcomes, describe the full experiment, its output and resource counts, and the assumptions you would verify before interpreting its output as signed Ising couplings.

If the expected error of one matched coupling is $O(N^{-1/2})$ and its mean-square error is $O(N^{-1})$, how many shared shots suffice for each schedule when the pair error bounds are summed over $r$ gates?

[Scientific account](../science/README.md) · [Model](../science/model.md) · [Sample complexity](../science/sample-complexity.md) · [Noise and robustness](../science/noise.md) · [Calibrated parallel ZZ gates](../science/calibrated-gates.md)
