# Phase 3: single-donor hyperfine operator

## Status

`PROPOSED — EXPLICIT NUCLEAR-SPIN SPACE ABSENT`

## Objective

Extend the verified single-donor orbital state into an electron--31P nuclear-spin model
without confusing orbital reduction with hyperfine parameter extraction.

## State space

The model must identify

\[
\mathcal H_{\mathrm{orb}}
\otimes
\mathcal H_{S=1/2}
\otimes
\mathcal H_{I=1/2},
\]

plus any magnetic-field or SOC structure. The Kane proposal may motivate this branch,
but it does not make every Si:P calculation a Kane-device model.

## Hyperfine operator

A general effective form is

\[
H_{\mathrm{hf}}(\epsilon)
=
\mathbf S\cdot A(\epsilon)\mathbf I.
\]

For an isotropic contact approximation, the scalar contact coefficient is proportional
to the properly normalized electron spin density at the donor nucleus. A complete tensor
may also contain anisotropic/dipolar contributions and cannot be inferred solely from
\(|\psi(r_P)|^2\).

A pseudopotential/Wannier parent does not automatically preserve the all-electron density
at the nucleus. The protocol must define an all-electron reconstruction, calibrated
atomistic model, or another reviewed estimator. Hyperfine extraction is therefore not a
simple readout from a six-valley coefficient vector.

## Required tasks

- [ ] Select contact-only versus tensor hyperfine scope.
- [ ] Select all-electron reconstruction or calibrated estimator.
- [ ] Define spin, magnetic-field, and frequency/energy units.
- [ ] Separate strain-only, electric-field-only, and combined controls.
- [ ] Verify tensor Hermiticity, frame transformations, and symmetry.
- [ ] Compare against withheld synthetic or literature controls without fitting and
      validating on the same values.

## Exit condition

A verified single-donor orbital state maps to a unit-bearing hyperfine scalar or tensor
through an explicit estimator with separate reconstruction/model uncertainty.

## References

- B. E. Kane, "A silicon-based nuclear spin quantum computer,"
  [Nature 393, 133--137 (1998)](https://doi.org/10.1038/30156).
- M. Usman *et al.*, "Strain and electric field control of hyperfine interactions for
  donor spin qubits in silicon,"
  [Phys. Rev. B 91, 245209 (2015)](https://doi.org/10.1103/PhysRevB.91.245209).
- [Physical Reference Specification v1](../../../../specification/ksdft2Effmass.physical-specification.v1.md), which does not yet select an explicit nuclear-spin or hyperfine output branch.
