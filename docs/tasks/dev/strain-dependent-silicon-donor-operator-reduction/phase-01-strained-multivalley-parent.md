# Phase 1: strained multivalley donor parent

## Status

`PROPOSED — REQUIRES PHASE 0`

## Objective

Construct an identified six-valley silicon donor parent before reducing valleys or
introducing nuclear-spin and two-donor operators.

## Valley basis

The continuum basis must explicitly order the conduction valleys, for example

\[
(+x,-x,+y,-y,+z,-z),
\]

and retain anisotropic longitudinal/transverse masses, valley wavevectors, Bloch phases,
and envelope coordinates. Valley labels cannot be inferred from six matrix indices.

For valley-axis unit vector \(n_\nu\), a general linear deformation-potential form is

\[
\Delta E_\nu(\epsilon)
=
\Xi_d\,\operatorname{tr}\epsilon
+
\Xi_u\,n_\nu^{\mathsf T}\epsilon n_\nu.
\]

Only relative valley splitting remains after subtracting a declared common hydrostatic
energy shift. The frequently used \(1/3\) and \(-2/3\) coefficients depend on this
subtraction, strain symmetry, axis and sign conventions. No value of
\(\Xi_u\) is selected here; a future value needs an exact source, model branch,
units, and convention review.

The Herring--Vogt coordinate transformation for anisotropic effective masses and the
deformation-potential energy model are related tools but must not be treated as one
unnamed formula.

## Donor and central-cell operator

The donor parent includes a long-range screened contribution and a short-range
central-cell/intervalley operator. The six-by-six central-cell matrix must follow the
selected site symmetry and distinguish diagonal and inequivalent intervalley channels.
Filling every entry with one scalar coupling is an analytic toy, not an admitted P:Si
central-cell model.

The atomistic route must begin from matched strained pristine-Si and neutral P:Si parents,
common-space and energy alignment, and the extracted P-induced impurity operator. The
neutral-supercell perturbation must not be relabeled as an ionized donor-core potential.

## Required tasks

- [ ] Define the ordered valley basis and reciprocal/real-space conventions.
- [ ] Define strain-energy response including hydrostatic and uniaxial terms.
- [ ] Define anisotropic kinetic/envelope operators and boundary conditions.
- [ ] Define central-cell channel symmetry and parameter provenance.
- [ ] Define strain correlation between reference and deformed valley spaces.
- [ ] Add zero-strain cubic-symmetry and strain-splitting analytic controls.

## Exit condition

The complete strained single-donor orbital parent is Hermitian, unit-bearing,
symmetry-checked, and independently reconstructable. It does not yet define hyperfine or
donor-pair exchange.

## References

- W. Kohn and J. M. Luttinger, "Theory of donor states in silicon,"
  [Phys. Rev. 98, 915--922 (1955)](https://doi.org/10.1103/PhysRev.98.915).
- J. K. Gamble *et al.*, "Multivalley effective mass theory simulation of donors in
  silicon," [Phys. Rev. B 91, 235318 (2015)](https://doi.org/10.1103/PhysRevB.91.235318).
- B. Voisin *et al.*, "Valley population of donor states in highly strained silicon,"
  [Mater. Quantum Technol. 2, 025002 (2022)](https://doi.org/10.1088/2633-4356/ac5d1d).
- [Continuum donor channel definitions](../../../research/ksdft2Effmass.09.md#material-specific-channel-structure).
- [Semiconductor effective-mass source disposition](../../../research/literature-reviews/impurity-defect-1d/claim-to-source-matrix.md#semiconductor-effective-mass-sources).
