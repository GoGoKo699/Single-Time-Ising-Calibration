# Noise and perturbations

## Local Ramsey visibility

After the evolution, allow a fixed independent single-qubit channel on each site whose adjoint obeys

```math
\Phi_i^\dagger(Z_i)=Z_i,\qquad
\Phi_i^\dagger(X_i+iY_i)=c_i(X_i+iY_i),\qquad
0\lt v\le |c_i|\le1.
```

A rotation about $Z$ and $Z$ dephasing give this model with complex $c_i$. The product-channel assumption and the unchanged $Z_j$ imply

```math
r_i^{\rm obs}=c_i r_i,\qquad s_{ij}^{\rm obs}=c_i s_{ij}.
```

The unknown factor cancels in the local Pauli ratio, and the observed contrast has lower bound $bv$. The [finite-shot estimate](sample-complexity.md#locally-addressed-guarantee) is therefore

```math
N=O\!\left(\frac{1}{v^2}\frac{\sigma^2}{\epsilon^2}
                 \log\frac{n}{\delta}\right).
```

This statement permits arbitrary phase in $c_i$. For the global echo circuit the same shot order follows when the $c_i$ are real and positive. In that case $`\langle Y_i\rangle=0`$ and $`\langle X_iZ_j\rangle=0`$ remain true, and the denominator is bounded below by $2bv$. An arbitrary unknown complex $c_i$ generally changes the tilted-basis identities.

Pure $Z$ dephasing during the free interval can be moved to the output when its channel commutes with the ideal Ising evolution. Local basis choice and detector calibration remain trusted in this model. Readout confusion on $Z_j$, state-preparation errors, and correlations in the output channels can alter the ratio.

## Matching visibility dependence

Use the [same disjoint-pair family](sample-complexity.md#collective-fixed-copy-lower-bound) with $`J=\pm2\epsilon`$ and apply pure $Z$ dephasing of visibility $v$ to each qubit. This channel applies $Z$ with probability $(1-v)/2$. In the $X$ basis, the pair state before dephasing is

```math
\cos a\,|++\rangle \mp i\sin a\,|--\rangle,\qquad a=2t\epsilon .
```

The two single flips produce an identical normalized odd-parity block $I/2$ for both signs. The even block has weight $w=(1+v^2)/2$ and its normalized Bloch vectors for the two signs are

```math
\left(0,\ \pm\frac{v}{w}\sin(2a),\ \frac{v}{w}\cos(2a)\right)
```

up to swapping the sign labels. In fact, zero or two flips occur with combined probability $w$, and the difference of their probabilities is $v$. The standard two-dimensional formula for squared root fidelity is $`\mathrm{Tr}(\rho\tau)+2\sqrt{\det\rho\,\det\tau}`$. For the even block it gives $`1-(v/w)^2\sin^2(2a)`$. Taking the root and adding the common odd contribution gives the full pair root fidelity

```math
F=(1-w)+w\sqrt{1-(v/w)^2\sin^2(4t\epsilon)}
\ \ge\ 1-2v^2\sin^2(4t\epsilon).
```

Here root fidelity is $`F(\rho,\tau)=\|\sqrt\rho\sqrt\tau\|_1`$. The inequality uses $`\sqrt{1-x}\ge1-x`$ and $`w\ge1/2`$. In the stated precision regime, $`4t\epsilon\le1/2`$, so $`-2\log F\le C v^2(t\epsilon)^2`$ for an absolute constant $C$. At $v=1$ the expression reduces to the pure-state overlap. At $v=0$ it gives $F=1$, as complete dephasing leaves the same computational-basis distribution for both signs.

After $N$ copies, fidelity multiplicativity and the trace distance upper bound in terms of fidelity give one-pair optimal error at least $`(1-\sqrt{1-F^{2N}})/2`$. Tensoring the one-pair discrimination dual gives the same product rule for full-string success as in the ideal case. With $`m=\lfloor n/2\rfloor`$ and $`\alpha=1-(1-\delta)^{1/m}`$, the necessary condition and shot bound are

```math
F^{2N}\le4\alpha(1-\alpha),\qquad
N\ge\frac{\log(1/[4\alpha(1-\alpha)])}{-2\log F}.
```

The numerator is $`\Omega(\log(n/\delta))`$ throughout the stated regime, including one pair. This proves the matching $`\Omega(v^{-2}(\sigma/\epsilon)^2\log(n/\delta))`$ lower bound with arbitrary collective readout in the fixed-copy model. The hard subclass can use the same known $v$ at every site.

## Additional diagonal interactions

Suppose the Hamiltonian during the free interval also contains $`G=\sum_{S:\,|S|\ge3} g_S Z_S`$ with real coefficients and $`Z_S=\prod_{k\in S}Z_k`$. Let

```math
\beta_i=\left(\sum_{S\ni i} |g_S|^2\right)^{1/2}.
```

In the local circuit, a single-site flip adds the function $`L_i(z_{-i})=\sum_{S\ni i} g_S \prod_{k\in S\setminus\{i\}}z_k`$ to the phase generator. Its squared mean is $`\beta_i^2`$ by orthogonality of distinct products of independent signs. In each affected moment, the original phase acquires a factor $e^{2itL_i}$. Since $`|e^{ix}-1|\le|x|`$, both complex means $r_i$ and $s_{ij}$ change by at most $`2t\beta_i`$, independently of the spectator count. If both moment errors, including sampling, are bounded by $`e_i\le b/2`$, the local ratio estimate obeys

```math
|\widehat J_{ij}-J_{ij}|\le \frac{1+q}{bt}\,e_i.
```

For example, use $`e_i=2t\beta_i+\sqrt2\eta`$ with the simultaneous sampling bound for the local coordinates. This gives a coefficient bias bound of order $`\beta_i`$ at infinite data.

In the global echo, all odd-weight diagonal terms in $G$ cancel exactly. The even-weight terms commute with the echo pulse and remain. The echoed state is still invariant under $R$ and still has uniform computational-basis probabilities. The tilted readout therefore continues to give the single-site $r_i$ and the sum of the mixed correlators. With $`\beta_i`$ defined using the remaining even-weight terms, both the global numerator and denominator differ from their ideal values by at most $`2t(\beta_i+\beta_j)`$. If this quantity is at most $b$, the bias at infinite data is bounded by $`(1+q)(\beta_i+\beta_j)/b`$. With sampling, add the simultaneous moment errors from the [global readout bound](sample-complexity.md#global-readout-guarantee) before applying the quotient inequality.

## Finite pulse and readout errors

A general error bound can be stated directly in terms of measured moments. Suppose every true observed one-site plus moment and each of the two pair moments lies within $`\kappa`$ of its ideal counterpart. On the simultaneous sampling event with deviation $`\eta`$, the global estimator then obeys

```math
|\widehat J_{ij}-J_{ij}|
\le \frac{3+2\sqrt3 q}{2bt}(\eta+\kappa)
\qquad\text{if }\eta+\kappa\le\frac{b}{2\sqrt3}.
```

The proof is the [same perturbation inequality](sample-complexity.md#global-readout-guarantee) with total deviation $`\eta+\kappa`$. This provides an additive error budget once a physical model or a calibration supplies $`\kappa`$.

For example, consider two finite-duration control pulses whose drift-free unitaries are exactly $R$. Pad the ideal evolution by those same pulses with the native drift off during them. During the actual pulses let the drift be $H+V(u)$, and during the two free intervals let the Hamiltonian be $H+V(u)$. A time-dependent unitary comparison in the interaction picture bounds the operator norm difference between actual and padded ideal evolutions by

```math
\Delta=\int_{\rm free}\|V(u)\|_\infty\,du
       +\int_{\rm pulses}\|H+V(u)\|_\infty\,du .
```

In the interaction picture of the padded ideal evolution, the relative propagator has generator unitarily conjugate to the difference of the physical generators. Integrating its derivative bounds its distance from identity by the stated integrals. For any measured observable of norm at most one, the unitary comparison changes its expectation by at most $`2\Delta`$. This follows by expanding the two differences in $`U^\dagger M U-U_0^\dagger M U_0`$. If the analysis observable at every site is also within $`\nu`$ in operator norm of the intended one, tensoring local observables adds at most $`\nu`$ for one site and $`2\nu`$ for a pair, so $`\kappa=2\Delta+2\nu`$ is sufficient. This norm estimate can grow with register size. The bounded ideal shot count therefore does not by itself give a size-independent tolerance to arbitrary noncommuting drift or finite control pulses.

If the two free intervals have lengths $t_1$ and $t_2$ with $t_1+t_2=t$ and otherwise ideal pulses, the pair Hamiltonian remains unchanged and the residual one-body phase is $(t_1-t_2)h_i$ on site $i$. The local Pauli quotient is unchanged if local Pauli readout is available. For the tilted global readout, the deviation can be bounded sitewise by comparing the residual local $Z$ rotations with identity. A single-site moment changes by at most $2|(t_1-t_2)h_i|$, and a pair moment by at most $2|(t_1-t_2)h_i|+2|(t_1-t_2)h_j|$.
