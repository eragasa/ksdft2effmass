# Candidate 2D validation track: strained Sr2RuO4

## Status

`PROPOSED MATERIAL TARGET — NOT AN AUTHORIZED CALCULATION OR SELECTED MODEL`

Sr2RuO4 is scientifically relevant to strain-tuned multiorbital superconductivity, but
it is not an "unassailable" computational benchmark. Its correlated normal state,
spin--orbit coupling, oxygen hybridization, unresolved pairing mechanism, and
strain-dependent symmetry make it a demanding validation target. The corresponding
synthetic three-orbital model is the appropriate first software benchmark.

## Literature anchors requiring protocol-level citation

Taniguchi *et al.* reported enhancement of the transition temperature to 3.3 K under
in-plane uniaxial pressure, with the [100] direction more favorable than [110] and a
possible connection to the gamma-sheet van Hove singularity
([JPSJ 84, 014707 (2015)](https://doi.org/10.7566/JPSJ.84.014707)). Steppke *et al.*
reported a peak from approximately 1.5 K to 3.4 K near 0.6% compression and calculations
consistent with a nearby Lifshitz transition
([Science 355, eaaf9398 (2017)](https://doi.org/10.1126/science.aaf9398)).

This bounded attribution was checked against the authors' abstracts for
[arXiv:1501.02868v1](https://arxiv.org/abs/1501.02868v1) and
[arXiv:1604.06669v2](https://arxiv.org/abs/1604.06669v2), not a full-text methods
review or reproduction of either experiment.

These results motivate a target; they do not select DFT settings, a pairing model, or an
admitted strain interval. In particular, a 0--2% scan must not be adopted without
structural, numerical, and literature justification.

## Synthetic three-orbital control

A first control may use an ordered orbital basis

\[
(d_{xz},d_{yz},d_{xy})
\]

on a two-dimensional tetragonal lattice. A spinless three-component representation is
only a normal-state control. A spinful model with spin--orbit coupling has at least six
components before Nambu doubling.

The protocol should define a Hermitian field

\[
H_0(k,\epsilon)=
\begin{pmatrix}
\xi_{xz} & g_{xz,yz} & g_{xz,xy}\\
g_{xz,yz}^{*} & \xi_{yz} & g_{yz,xy}\\
g_{xz,xy}^{*} & g_{yz,xy}^{*} & \xi_{xy}
\end{pmatrix}
\]

with every diagonal dispersion, hybridization, energy unit, reciprocal convention, and
symmetry transformation stated explicitly. Strain-dependent hopping may be parameterized
as

\[
t_a^{\alpha\beta}(\epsilon)
=t_a^{\alpha\beta}(0)
\left(1+\lambda_a^{\alpha\beta}\epsilon_{xx}\right),
\]

but the sign of compression, coefficients, transverse response, onsite response, and
validity range must be selected rather than inferred. Holding all transverse terms fixed
is a named synthetic control, not a material law.

## First-principles route

A future material route follows the
[Quantum ESPRESSO/Wannier90 provider pipeline](phase-01a-qe-wannier90-provider-pipeline.md).
The three low-energy sheets have substantial Ru-t2g character, but the admitted Wannier
orbitals need not be pure atomic Ru orbitals; oxygen hybridization and disentanglement
must be retained in the basis and provenance. "All oxygen bands are far away" is not an
admissible basis argument.

Before execution, select:

- crystallographic cell, [100] strain convention, internal-coordinate relaxation, and
  transverse boundary condition;
- scalar-relativistic versus spinor/SOC parent;
- exchange--correlation and any correlation correction;
- Wannier projections, windows, rank, and localization controls;
- Fermi-energy alignment across strain; and
- construction and withheld validation meshes.

## Validation ladder

1. **Analytic software control:** reproduce exact matrices, eigenvalues, symmetry, and a
   prescribed van Hove crossing in the synthetic model.
2. **Provider representation:** reproduce admitted DFT bands with the Wannier
   representation over construction and withheld meshes.
3. **One-particle reduction:** reproduce selected low-energy spectra and quantify the
   omitted-Q contribution with independent residuals.
4. **Interaction model:** separately define and reduce a four-fermion vertex.
5. **Superconducting observable:** solve the selected pairing problem and compare only
   observables that the protocol defines.

A peak in density of states near a van Hove crossing is a useful normal-state diagnostic.
It does not prove that an automatically calculated pairing interaction must peak at the
same strain. That conclusion requires a declared interaction and pairing kernel and may
be altered by correlations, spin fluctuations, SOC, and symmetry-channel competition.

## Candidate acceptance metrics

- basis- and unit-identified Wannier interpolation error;
- strain-dependent van Hove energy relative to the admitted Fermi reference;
- Fermi-surface topology and Lifshitz-transition bracket;
- retained/exterior spectral separation and resolvent conditioning;
- reduced-spectrum and eigenprojector errors on withheld points; and
- only after Phase 4, pairing-kernel and gap-equation residuals.
