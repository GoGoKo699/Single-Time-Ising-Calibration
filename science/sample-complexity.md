# Sample complexity

The target is $`\max_{i\lt j}|\widehat J_{ij}-J_{ij}|\le\epsilon`$` with probability at least `$`1-\delta`$`. Assume `$`0\lt \epsilon\le \sigma/2`$` and `$`0\lt \delta\le 1/4`$`, with `$`t=(4\sigma)^{-1}`$`. Define `$b=e^{-1/4}$` and `$`q=\tan(1/2)`$ as in the [model](model.md). Constants below are absolute.

## Global readout guarantee

Use $`K`$ independent shots in each of the two readout bases. Form sample averages for the $`n`$ one-site moments on the plus setting and both settings' pair moments. There are $`n^2`$ real quantities. Every quantity is the mean of binary variables with range $`[-1,1]`$, so taking

```math
K\ge \frac{2}{\eta^2}\log\!\left(\frac{2n^2}{\delta}\right)
```

makes every deviation at most $`\eta`$` except on an event of probability at most `$`\delta`$. The same shot can enter every estimate, since this union bound only needs independence between repetitions within each estimate.

For an edge, put $`d=r_i+r_j`$, $`u=(3/2)(C_+-C_-)`$, and apply the empirical versions of these formulas. The simultaneous event gives $`|\widehat d-d|\le 2\sqrt3\,\eta`$` and `$`|\widehat u-u|\le3\eta`$`. Let `$`\eta\le b/(2\sqrt3)`$`, so `$`\widehat d\ge b`$` because `$`d\ge2b`$`. Using `$`|u/d|\le q`$ gives

```math
\left|\frac{\widehat u}{\widehat d}-\frac{u}{d}\right|
\le \frac{3+2\sqrt3\,q}{b}\,\eta .
```

The derivative of the real arctangent has magnitude at most one. Hence it suffices to take

```math
\eta=\min\!\left\{\frac{b}{2\sqrt3},
\frac{2bt\epsilon}{3+2\sqrt3\,q}\right\}.
```

The total number of shots is $`2K=O((\sigma/\epsilon)^2\log(n/\delta))`$`. An implementation can return zero for an estimate with an unusable denominator, or clip the denominator at `$b$. Neither choice changes the estimate on the success event.

## Locally addressed guarantee

For each repetition, let $`B_i`$ be the selected Pauli axis and $`m_i\in\{-1,1\}`$ its outcome. Define

```math
W_i=3m_i(\mathbf1_{B_i=X}+i\mathbf1_{B_i=Y}),\qquad
V_i=3m_i\mathbf1_{B_i=Z}.
```

The ensemble means of $`W_i`$ and $`W_iV_j`$ are $`r_i`$ and $`s_{ij}`$. One can estimate both orientations of every pair using $`2n^2`$ real and imaginary coordinates. Each coordinate has absolute value at most $`9`$. Thus

```math
N\ge\frac{162}{\eta^2}\log\!\left(\frac{4n^2}{\delta}\right)
```

makes the largest coordinate error at most $`\eta`$` with probability at least `$`1-\delta`$`. This also holds in the [local visibility model](noise.md#local-ramsey-visibility) with ideal basis selection and detection. If each `$`|r_i|\ge bv`$` for a known `$`0\lt v\le1`$`, taking `$`\eta\le bv/(2\sqrt2)`$` ensures `$`|\widehat r_i|\ge bv/2`$. The quotient satisfies

```math
\left|\frac{\widehat s_{ij}}{\widehat r_i}-\frac{s_{ij}}{r_i}\right|
\le \frac{2\sqrt2(1+q)}{bv}\,\eta .
```

The proof writes the numerator over $`\widehat r_i`$` as `$`(\widehat s_{ij}-s_{ij})-(s_{ij}/r_i)(\widehat r_i-r_i)`$. Choosing

```math
\eta=\min\!\left\{\frac{bv}{2\sqrt2},
\frac{bv\,t\epsilon}{\sqrt2(1+q)}\right\}
```

therefore gives simultaneous accuracy with $`N=O(v^{-2}(\sigma/\epsilon)^2\log(n/\delta))`$`. Use `$v=1$` in the ideal model. Either directed estimate satisfies the bound, and averaging the two preserves it. Output clipping to `$`[-\sigma,\sigma]`$ also preserves it.

## Collective fixed-copy lower bound

Here the supplied quantum data are $`N`$ copies of the stated fixed-time product-input output, with arbitrary joint measurement and classical postprocessing allowed. Consider $`m=\lfloor n/2\rfloor`$` disjoint pairs with `$h_i=0$`, each carrying an independent uniform sign `$`s_\ell\in\{+1,-1\}`$` and coefficient `$`2\epsilon s_\ell`$`. All other interactions vanish. The row constraint holds, and an entrywise `$`\epsilon`$-accurate reconstruction determines the full sign string. The echoed and un-echoed output states coincide for this family.

For one pair the alternatives after one evolution have overlap $`\cos(4t\epsilon)`$`. After `$N$ copies the binary Helstrom success probability is

```math
p_*=\frac{1+\sqrt{1-\cos^{2N}(4t\epsilon)}}{2}.
```

The optimal probability of recovering the entire sign string is $`p_*^m`$. Product measurements attain this value. For the converse, let $`\Gamma`$` be a positive optimal dual operator for the one-pair equal-prior state discrimination problem. It satisfies `$`\Gamma\succeq \rho_\pm/2`$`, where `$`\rho_\pm`$` are the `$N$`-copy pair states, and `$`\mathrm{Tr}\Gamma=p_*`$`. Tensor products preserve the ordering of positive operators. Therefore `$`\Gamma^{\otimes m}`$` dominates every sign-string state divided by `$2^m$` and bounds its average success by `$p_*^m$. This argument also applies to mixed pair states.

If the algorithm succeeds on every Hamiltonian with probability $`1-\delta`$`, then `$`p_*^m\ge1-\delta`$`. Let `$`\alpha=1-(1-\delta)^{1/m}`$`. Since `$`\alpha\le1/4`$, the Helstrom formula implies

```math
N\ge
\frac{\log(1/[4\alpha(1-\alpha)])}{-2\log\cos(4t\epsilon)} .
```

This bound is positive even for one pair at $`\delta=1/4`$`. For all `$`m\ge1`$` and `$`\delta\le1/4`$`, the numerator is at least `$`\log(4/3)`$` and at least `$`\log(3m/(16\delta))`$`, since `$`\alpha\le4\delta/(3m)`$`. Together these bounds give `$`\Omega(\log(m/\delta))`$`, and `$`-2\log\cos(4t\epsilon)\le2(4t\epsilon)^2`$. The lower bound matches the upper shot order. It applies to this fixed-time copy interface, including arbitrary collective output readout. Other models can change the prepared states, interrogation times or coherent access.

## Resources

| Resource | Global echo and tilted bases | Local Pauli readout |
| --- | --- | --- |
| Fresh preparations and final readouts | One of each per shot, on $`n`$ sites | One of each per shot, on $`n`$ sites |
| Native evolution | Two half intervals totaling $`t`$ per shot | One interval of length $`t`$ per shot |
| Trusted quantum control | Two global $`X`$ pulses and a common analysis rotation per shot | One selected analysis rotation per site per shot |
| Gate and readout count | $`O(n)`$ site operations per shot with a constant number of global layers | $`O(n)`$ per shot |
| Classical records | $`O(n)`$ outcome bits and one global basis label per shot | $`O(n)`$ outcomes and basis labels per shot |
| Straightforward reconstruction | $`O(Nn^2)`$ arithmetic and $`O(n^2)`$ streaming accumulators for $`N`$ total shots | $`O(Nn^2)`$ arithmetic and $`O(n^2)`$ streaming accumulators |

Total native free-evolution time is $`Nt`$ for $`N`$ total shots. A wall-time estimate also charges reset, pulse and detection durations. The explicit output has $`\binom n2`$` coefficients, including estimates for nonedges. The logarithmic dependence on `$n$ counts repeated device preparations. It leaves the classical output size and the per-shot readout width in the resource account.
