# Model and exact reconstruction

## Supplied Hamiltonian and controls

Let $`n\ge 2`$. A register evolves repeatedly under the same Hamiltonian

```math
H=\sum_i h_i Z_i+\sum_{i<j}J_{ij}Z_iZ_j ,
```

where $h_i,J_{ij}$ are real, $J_{ij}=J_{ji}$ and $J_{ii}=0$. The graph and signs are unknown. A supplied bound $`\sigma>0`$ satisfies $`\max_i(\sum_{j\ne i}J_{ij}^2)^{1/2}\le\sigma`$. The fields $h_i$ need no bound for the ideal circuits. If $`\sigma=0`$ is supplied, all pair coefficients are zero. The objective is the pair-coupling matrix in the calibrated $Z$ axes.

Set $`t=(4\sigma)^{-1}`$ and prepare $`|+\rangle^{\otimes n}`$ for each shot. The device supplies the forward Ising evolution. Readout returns one outcome per site, and the rotation axes and outcome signs are trusted. The locally addressed circuit uses one uninterrupted interval of length $t$. The globally addressed circuit uses two half intervals and ideal global $X$ pulses. Both take fresh preparations and keep classical records. Each shot has a single final measurement and there is no quantum memory between shots.

Write $`\theta_{ij}=2tJ_{ij}`$ and put

```math
b=e^{-1/4},\qquad q=\tan(1/2).
```

Then $`|\theta_{ij}|\le 1/2`$ and $`|\tan\theta_{ij}|\le q`$. The stated time makes the inverse single valued and keeps the Ramsey contrast uniformly positive in the formulas below.

## Forward correlators

For the state $`e^{-itH}|+\rangle^{\otimes n}`$, define

```math
r_i=\langle X_i+iY_i\rangle,\qquad
s_{ij}=\langle (X_i+iY_i)Z_j\rangle\quad(i\ne j).
```

The computational basis values are $`z_k\in\{+1,-1\}`$. Since $`X_i+iY_i=2|0\rangle_i\langle1|`$, the energy difference at a single flipped site contributes $`\exp(2it[h_i+\sum_{k\ne i}J_{ik}z_k])`$ to the expectation, averaged over the uniform $z_{-i}$. The extra factor in $s_{ij}$ is $z_j$. Averaging each sign gives

```math
\begin{aligned}
r_i &= e^{2ith_i}\prod_{k\ne i}\cos\theta_{ik},\\
s_{ij} &= i e^{2ith_i}\sin\theta_{ij}\prod_{k\ne i,j}\cos\theta_{ik},\\
\frac{s_{ij}}{r_i}&=i\tan\theta_{ij}.
\end{aligned}
```

Thus $`J_{ij}=(2t)^{-1}\arctan\big(\mathrm{Im}(s_{ij}/r_i)\big)`$, with the principal real arctangent. The quotient removes the unknown local field and the other couplings in that row. The function $`\log\cos x+x^2`$ is even, vanishes at zero, and has nonnegative second derivative on $[-1/2,1/2]$. Consequently

```math
|r_i|\ge \exp\!\left(-\sum_{k\ne i}\theta_{ik}^2\right)\ge b.
```

This row Euclidean norm bound controls the product of cosines even when the number of neighbors grows. For example, a row with $n-1$ couplings of magnitudes $`\sigma/\sqrt{n-1}`$ has contrast at least $b$ at the stated time.

## Local Pauli readout

Use one evolution of duration $t$ with the fields present. Independently choose $X$, $Y$ or $Z$ with probability $1/3$ at each site and store the choices and corresponding binary outcomes. A Pauli moment on one or two sites gets an inverse-probability factor of $3$ or $9$ when those bases match, and a factor of zero otherwise. One shared dataset yields all the $r_i$ and $s_{ij}$. Apply the real arctangent of their ratio to return each signed coupling.

## Global echo and two tilted bases

Use $`R=X^{\otimes n}`$. In chronological order, evolve for $t/2$, apply $R$, evolve for $t/2$, and apply $R$ to restore the frame. The unitary is

```math
R e^{-itH/2}R e^{-itH/2}
=e^{-itRHR/2}e^{-itH/2}
=e^{-it\sum_{i<j}J_{ij}Z_iZ_j}.
```

The middle equality combines commuting diagonal generators. Conjugating by $R$ flips every one-body field and preserves every pair term. The final state is invariant under $R$, and its computational basis probabilities remain uniform. These properties give $`\langle Y_i\rangle=\langle Z_i\rangle=\langle X_iZ_j\rangle=\langle Z_iX_j\rangle=0`$ for $`i\ne j`$. After the echo $`r_i=\langle X_i\rangle\ge b`$ and

```math
\langle Y_iZ_j+Z_iY_j\rangle
=(r_i+r_j)\tan\theta_{ij}.
```

Measure every qubit along $`A_+=(X+Y+Z)/\sqrt{3}`$ on one set of shots and along $`A_-=(X+Y-Z)/\sqrt{3}`$ on the other. These are unit Bloch vectors, so the product correlators are averages of binary products. With $`C_\pm(i,j)=\langle A_{\pm,i}A_{\pm,j}\rangle`$,

```math
r_i=\sqrt{3}\langle A_{+,i}\rangle,\qquad
\frac{3}{2}\big[C_+(i,j)-C_-(i,j)\big]
=\langle Y_iZ_j+Z_iY_j\rangle .
```

The second identity uses the cancellation of the $XX$, $XY$, $YX$, $YY$ and $ZZ$ terms in the difference and the vanishing of $XZ$ and $ZX$. Hence the global estimator is

```math
J_{ij}=\frac{1}{2t}
\arctan\!\left(
\frac{3[C_+(i,j)-C_-(i,j)]}{2(r_i+r_j)}
\right).
```

Each shot uses one common analysis axis and retains site-resolved outcomes. Repeated shots use the same total native evolution time $t$ in both settings.

## Sign ambiguity under global X readout

In the echoed model, choose signs $`g_i\in\{+1,-1\}`$ and replace $J_{ij}$ by $g_i g_j J_{ij}$. Conjugating by $X$ on precisely the sites with $g_i=-1$ implements this change of Hamiltonian. The conjugation fixes the plus input and commutes with every projector of global $X$ readout. The full distribution of its outcome string is therefore invariant, even if data are taken at several durations. The mixed terms in the tilted-axis difference change with the signed coupling and remove this ambiguity for the stated duration and calibrated axes.

## Two sites

With a single coefficient $J=J_{12}$, let $`\theta=2tJ`$. The local circuit gives $`r_1=e^{2ith_1}\cos\theta`$ and $`s_{12}=ie^{2ith_1}\sin\theta`$. The global circuit gives $`r_1=r_2=\cos\theta`$ and $`C_+(1,2)-C_-(1,2)=4\sin\theta/3`$. Both ratios are $`\tan\theta`$. At $J=0$ the ratio is zero, and replacing $J$ by $-J$ reverses its sign. As a concrete branch-boundary check, $`J=-\sigma`$ gives $`\theta=-1/2`$ and positive contrast $`\cos(1/2)`$.

Read the [finite-shot guarantees](sample-complexity.md) and [hardware error model](noise.md) for how estimated moments enter these formulas.
