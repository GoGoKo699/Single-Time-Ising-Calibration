#!/usr/bin/env python3
"""Finite checks for the two fixed-time Ising calibration protocols."""

from itertools import combinations, product

import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
A_PLUS = (X + Y + Z) / np.sqrt(3)
A_MINUS = (X + Y - Z) / np.sqrt(3)


def spin_strings(n):
    return np.array(list(product([1, -1], repeat=n)))


def energies(spins, fields, couplings):
    return spins @ fields + np.einsum("bi,ij,bj->b", spins, couplings, spins) / 2


def plus_state(n):
    return np.full(2**n, 2 ** (-n / 2), dtype=complex)


def evolved_state(spins, fields, couplings, time):
    return np.exp(-1j * time * energies(spins, fields, couplings)) * plus_state(len(fields))


def echoed_state(spins, fields, couplings, time):
    half_evolution = np.exp(-0.5j * time * energies(spins, fields, couplings))
    midpoint_state = (half_evolution * plus_state(len(fields)))[::-1]
    return (half_evolution * midpoint_state)[::-1]


def density(state):
    return np.outer(state, state.conj())


def local_longitudinal_channel(rho, spins, visibilities, phases):
    coherences = np.ones(rho.shape)
    for i, visibility in enumerate(visibilities):
        same_spin = np.equal.outer(spins[:, i], spins[:, i])
        coherences *= np.where(same_spin, 1, visibility)
    phase = np.exp(-0.5j * (spins @ phases))
    return coherences * np.outer(phase, phase.conj()) * rho


def kron_all(operators):
    result = np.ones((1, 1))
    for operator in operators:
        result = np.kron(result, operator)
    return result


def expectation(rho, n, local_operators):
    operator = kron_all(local_operators.get(i, I) for i in range(n))
    return np.trace(rho @ operator)


def local_means(rho, n):
    r = np.array([expectation(rho, n, {i: X + 1j * Y}) for i in range(n)])
    s = np.zeros((n, n), dtype=complex)
    for i in range(n):
        for j in range(n):
            if i != j:
                s[i, j] = expectation(rho, n, {i: X + 1j * Y, j: Z})
    return r, s


def fit_local(r, s, time):
    directed = np.arctan(np.imag(s / r[:, None])) / (2 * time)
    result = (directed + directed.T) / 2
    np.fill_diagonal(result, 0)
    return result


def fit_global(mean_plus, correlations_plus, correlations_minus, time):
    r = np.sqrt(3) * mean_plus
    denominators = r[:, None] + r[None, :]
    contrasts = 1.5 * (correlations_plus - correlations_minus)
    result = np.arctan(contrasts / denominators) / (2 * time)
    np.fill_diagonal(result, 0)
    return result


def exact_global_means(rho, n, axis):
    mean = np.array([expectation(rho, n, {i: axis}).real for i in range(n)])
    correlations = np.eye(n)
    for i, j in combinations(range(n), 2):
        correlations[i, j] = expectation(rho, n, {i: axis, j: axis}).real
        correlations[j, i] = correlations[i, j]
    return mean, correlations


def product_axis_distribution(rho, axes):
    spectra = [np.linalg.eigh(axis) for axis in axes]
    eigenvalues, eigenvectors = zip(*spectra)
    basis = kron_all(eigenvectors)
    probabilities = np.maximum(np.diag(basis.conj().T @ rho @ basis).real, 0)
    probabilities /= probabilities.sum()
    outcome_table = np.rint(list(product(*eigenvalues))).astype(int)
    return outcome_table, probabilities


def sample_product_axis(rho, axes, count, generator):
    outcome_table, probabilities = product_axis_distribution(rho, axes)
    indices = generator.choice(len(probabilities), size=count, p=probabilities)
    return outcome_table[indices]


def sample_local_means(rho, n, count, generator):
    axes = (X, Y, Z)
    settings = generator.integers(0, len(axes), size=(count, n))
    distinct_settings, groups = np.unique(settings, axis=0, return_inverse=True)
    outcomes = np.empty_like(settings)
    for group, setting in enumerate(distinct_settings):
        indices = np.flatnonzero(groups == group)
        outcomes[indices] = sample_product_axis(
            rho, [axes[i] for i in setting], len(indices), generator
        )
    transverse_records = 3 * np.array([1, 1j, 0])[settings] * outcomes
    longitudinal_records = 3 * (settings == 2) * outcomes
    r = transverse_records.mean(axis=0)
    s = transverse_records.T @ longitudinal_records / count
    return r, s


def sampled_global_means(rho, n, axis, count, generator):
    outcomes = sample_product_axis(rho, [axis] * n, count, generator)
    return outcomes.mean(axis=0), outcomes.T @ outcomes / count


def psd_sqrt(matrix):
    eigenvalues, vectors = np.linalg.eigh(matrix)
    assert np.min(eigenvalues) >= -1e-12
    eigenvalues = np.where(eigenvalues > 1e-14, eigenvalues, 0)
    return (vectors * np.sqrt(eigenvalues)) @ vectors.conj().T


def root_fidelity(rho, sigma):
    return np.linalg.svd(psd_sqrt(rho) @ psd_sqrt(sigma), compute_uv=False).sum()


def check_pair_fidelity():
    spins = spin_strings(2)
    fields = np.zeros(2)
    max_error = 0.0
    for angle, visibility in product((0.01, 0.1, 0.25), (0, 0.013, 0.3, 0.81, 1)):
        couplings = np.array([[0, angle], [angle, 0]])
        rho_plus = density(evolved_state(spins, fields, couplings, 1))
        rho_minus = density(evolved_state(spins, fields, -couplings, 1))
        rho_plus = local_longitudinal_channel(rho_plus, spins, [visibility] * 2, fields)
        rho_minus = local_longitudinal_channel(rho_minus, spins, [visibility] * 2, fields)

        even_weight = (1 + visibility**2) / 2
        sine = np.sin(2 * angle)
        expected = 1 - even_weight + even_weight * np.sqrt(
            1 - (visibility / even_weight) ** 2 * sine**2
        )
        actual = root_fidelity(rho_plus, rho_minus)
        max_error = max(max_error, abs(expected - actual))
        assert actual >= 1 - 2 * visibility**2 * sine**2 - 1e-12
    assert max_error < 1e-12
    return max_error


def check_branch_endpoints():
    spins = spin_strings(2)
    fields = np.array([90.0, -105.5])
    time = 0.25
    for signed_coupling in (-1.0, 0.0, 1.0):
        couplings = np.array([[0, signed_coupling], [signed_coupling, 0]])
        rho = density(evolved_state(spins, fields, couplings, time))
        r, s = local_means(rho, 2)
        assert np.allclose(fit_local(r, s, time), couplings, rtol=0, atol=1e-13)


def main():
    fields = np.array([1.4, -2, 0.37, 5])
    couplings = np.array(
        [[0, 0.4, -0.3, 0.24], [0.4, 0, 0.15, -0.18],
         [-0.3, 0.15, 0, 0.52], [0.24, -0.18, 0.52, 0]]
    )
    n = len(fields)
    spins = spin_strings(n)
    row_bound = np.linalg.norm(couplings, axis=1).max()
    time = 1 / (4 * row_bound)
    rho = density(evolved_state(spins, fields, couplings, time))
    r, s = local_means(rho, n)
    assert np.min(np.abs(r)) >= np.exp(-0.25)
    local_error = np.max(np.abs(fit_local(r, s, time) - couplings))

    echo = echoed_state(spins, fields, couplings, time)
    reference_echo = evolved_state(spins, np.zeros(n), couplings, time)
    assert np.allclose(echo, reference_echo, rtol=0, atol=1e-13)
    echoed_rho = density(echo)
    mean_plus, correlations_plus = exact_global_means(echoed_rho, n, A_PLUS)
    _, correlations_minus = exact_global_means(echoed_rho, n, A_MINUS)
    global_fit = fit_global(mean_plus, correlations_plus, correlations_minus, time)
    global_error = np.max(np.abs(global_fit - couplings))

    gauge = np.array([-1, 1, 1, 1])
    gauge_couplings = np.outer(gauge, gauge) * couplings
    gauge_rho = density(echoed_state(spins, fields, gauge_couplings, time))
    _, x_probabilities = product_axis_distribution(echoed_rho, [X] * n)
    _, gauge_x_probabilities = product_axis_distribution(gauge_rho, [X] * n)
    assert np.allclose(x_probabilities, gauge_x_probabilities, rtol=0, atol=1e-13)
    gauge_mean, gauge_plus = exact_global_means(gauge_rho, n, A_PLUS)
    _, gauge_minus = exact_global_means(gauge_rho, n, A_MINUS)
    gauge_fit = fit_global(gauge_mean, gauge_plus, gauge_minus, time)
    assert np.allclose(gauge_fit, gauge_couplings, rtol=0, atol=1e-13)

    visibilities = np.array([0.2, 0.4, 0.9, 1])
    phases = np.array([0.31, -1.1, 2.4, -2.9])
    noisy_rho = local_longitudinal_channel(rho, spins, visibilities, phases)
    noisy_r, noisy_s = local_means(noisy_rho, n)
    complex_visibility = visibilities * np.exp(1j * phases)
    assert np.allclose(noisy_r, complex_visibility * r, rtol=0, atol=1e-13)
    assert np.allclose(noisy_s, complex_visibility[:, None] * s, rtol=0, atol=1e-13)
    noisy_error = np.max(np.abs(fit_local(noisy_r, noisy_s, time) - couplings))
    assert max(local_error, global_error, noisy_error) < 1e-12

    fidelity_error = check_pair_fidelity()
    check_branch_endpoints()

    generator = np.random.default_rng(20261130)
    shots = 32768
    sampled_r, sampled_s = sample_local_means(rho, n, shots, generator)
    sampled_plus, sampled_c_plus = sampled_global_means(
        echoed_rho, n, A_PLUS, shots // 2, generator
    )
    _, sampled_c_minus = sampled_global_means(
        echoed_rho, n, A_MINUS, shots // 2, generator
    )
    sampled_local = fit_local(sampled_r, sampled_s, time)
    sampled_global = fit_global(sampled_plus, sampled_c_plus, sampled_c_minus, time)
    local_shot_error = np.max(np.abs(sampled_local - couplings))
    global_shot_error = np.max(np.abs(sampled_global - couplings))
    assert max(local_shot_error, global_shot_error) < 0.12

    print(f"Four-site row bound {row_bound:.9f}; evolution time {time:.9f}")
    print(f"Exact local maximum coupling error {local_error:.3g}")
    print(f"Exact echoed global maximum coupling error {global_error:.3g}")
    print("Two global settings distinguished an X-readout sign ambiguity")
    print(f"Exact local visibility maximum coupling error {noisy_error:.3g}")
    print(f"Pair root-fidelity maximum error {fidelity_error:.3g}")
    print("Both signs at the guaranteed inverse branch endpoints and zero passed")
    print(f"{shots} local shots, maximum coupling error {local_shot_error:.4f}")
    print(f"{shots} global shots, maximum coupling error {global_shot_error:.4f}")


if __name__ == "__main__":
    main()
