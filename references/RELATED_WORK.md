# Related work

## Ising dynamics and calibration

Foss-Feig et al. derive arbitrary-range Ising correlation functions for product preparations, including single-spin coherences and multispin observables. The trigonometric factors in the present reconstruction come from the same forward dynamics. Here their ratio gives an exact signed inverse with a dimension-independent conditioning guarantee under a bound on the coupling row norm. [Foss-Feig et al., *New Journal of Physics* 15, 113008 (2013)](https://doi.org/10.1088/1367-2630/15/11/113008).

Guo et al. learn 44,850 Ising couplings on a 300-ion simulator using global manipulations, site-resolved readout and fits to data from several evolution times. Their physically guided fit also uses trap modeling. The two tilted readout axes here supply the mixed correlations needed for the signed inverse at a single duration, with explicit statistical guarantees under a row-norm promise. An experimental comparison would need pulse and readout calibration for the tilted axes as well as a common error metric. [Guo et al., *Science Advances* 11, eadt4713 (2025)](https://doi.org/10.1126/sciadv.adt4713).

## Statistical inference from local outcomes

Huang, Kueng and Preskill show how randomized local Pauli readout estimates many low-weight observables with logarithmic dependence on the number of observables. The local reconstruction uses that measurement idea for one- and two-qubit expectations. The contribution of the Ising inverse is a uniform conversion of those expectation errors to errors in signed Hamiltonian entries. The two global-axis variant uses bounded outcome products from two fixed settings. [Huang, Kueng and Preskill, *Nature Physics* 16, 1050–1057 (2020)](https://doi.org/10.1038/s41567-020-0932-7).

Baran and Heightman study learning general Hamiltonian parameters by randomizing local preparations, scheduling Pauli measurements and fitting time trajectories. Their Fisher-information analysis concerns a different duration and input model. The fixed-time converse here holds within the stated copy access, while the exact inverse uses the stricter commuting pairwise Ising model. [Baran and Heightman, arXiv:2507.21374v2 (2025)](https://arxiv.org/abs/2507.21374v2).

## Related repository

Two-Snapshot Hamiltonian Learning identifies a supplied bounded-degree Pauli pattern using two forward experiments that share an unknown prefix. Its chain result achieves inverse-square precision with logarithmic dependence on system size. Single-time Ising calibration assumes clean access to a static Ising interval and allows unknown, unbounded-degree graphs. The methods address different experimental promises. [Two-Snapshot Hamiltonian Learning](https://github.com/GoGoKo699/Two-Snapshot-Hamiltonian-Learning).
