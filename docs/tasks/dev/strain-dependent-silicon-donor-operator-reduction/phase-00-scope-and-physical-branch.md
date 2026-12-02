# Phase 0: scope and physical branch

## Status

`UNSELECTED — BLOCKS ALL Si:P QUBIT WORK`

## Objective

Define a controlled extension without altering the frozen primary P:Si specification by
implication.

## Required decisions

- [ ] **Control level:** synthetic valley model, continuum donor model, atomistic
      tight-binding model, or Kohn--Sham/Wannier provider route.
- [ ] **Physical system:** bulk single donor, donor near an interface, gated device,
      donor pair, or periodic donor array.
- [ ] **Isotope branch:** natural silicon or explicitly enriched 28Si; define how nuclear
      spins and isotope disorder enter beyond electronic Born--Oppenheimer DFT.
- [ ] **Donor charge/occupation:** neutral P_Si^0, ionized P_Si^+, one-electron donor pair,
      or two-electron donor pair.
- [ ] **Strain:** tensor/deformation-gradient convention, mechanical boundary condition,
      homogeneous versus localized field, and admitted magnitude.
- [ ] **Spin:** electron spin, 31P nuclear spin, SOC, magnetic field, and Zeeman
      conventions.
- [ ] **Observable:** valley populations, donor spectrum, hyperfine scalar/tensor,
      tunnel coupling, exchange, or qubit transition frequency.

The v1 neutral single-donor branch is spin-polarized and non-SOC. Adding explicit nuclear
spin or a donor-pair qubit Hamiltonian is a new state space, not a postprocessing label.
Likewise, the v1 dopant branch fixes host lattice vectors; homogeneous strained P:Si
requires a separately specified geometry branch with matched strained pristine-Si
references.

## Parent and error boundaries

Keep separate:

- Kohn--Sham parent-model error, including the PBE silicon gap;
- finite periodic-supercell and donor-image error;
- Wannier/admission and common-space alignment error;
- continuum/envelope and central-cell model error;
- valley-orbit reduction error;
- hyperfine or two-electron interaction model error; and
- device/environment effects such as interfaces, gates, electric fields, isotope
  disorder, and phonons.

## Exit condition

A reviewed branch record identifies the physical system, charge and isotope state,
geometry/strain, exact Hilbert spaces, spin conventions, parent route, observables, and
error channels. No strained DFT or qubit implementation begins before this record exists.

## References

- [Physical Reference Specification v1](../../../../specification/ksdft2Effmass.physical-specification.v1.md), especially the frozen P:Si branch and specialization gate.
- B. E. Kane, "A silicon-based nuclear spin quantum computer,"
  [Nature 393, 133--137 (1998)](https://doi.org/10.1038/30156).
- [Task-level literature anchors](index.md#literature-anchors).
