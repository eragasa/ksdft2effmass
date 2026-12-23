Caller-aligned band comparison
==============================

Import the supported comparison types from
:mod:`ksdft2effmass.analysis.band_comparison`, not from the analysis package root.

The diagnostic accepts observations declared as SCF followed by fixed-density
bands, with Quantum ESPRESSO or ABINIT provenance labels. Neither label selects or
runs a calculator. Supply complete tables of finite Python ``float`` eigenvalues
in hartree. Use the same ordered point and band indices, including multiplicities
and spin or channel meaning, and the same energy reference. The caller is responsible for
this correspondence. The comparator checks the declared metadata and completeness;
it cannot authenticate the declarations and does not permute rows, interpolate,
convert units, or shift energy references. A complete table covers the declared
samples and bands, not necessarily every physical band. Pairing by sorted energy
compares ordered values, not eigenstate trajectories through crossings.

The diagnostic reports the maximum paired absolute difference and tests it against
the specified nonnegative finite absolute tolerance using ``<=``. In exact arithmetic
this passes exactly when each paired difference is at most that tolerance. The Python
result uses floating-point differences; it is not a certificate for the exact-real
threshold decision. Mismatched declarations or missing spectra return a structured
rejection without a numerical value. If subtraction overflows, the action raises
``ValueError`` and returns no result. A manually constructed result does not attest
that a comparison ran. This API does not establish physical alignment, convergence,
or numerical agreement of two physical backends.

.. py:module:: ksdft2effmass.analysis.band_comparison

.. autoclass:: BandStructureObservation
   :members:

.. autoclass:: BandStructureObservationIdentity

.. autoclass:: DftBackend
   :members:

.. autoclass:: BandEnergyUnit
   :members:

.. autoclass:: BandComparisonSpecification
   :members:

.. autoclass:: BandStructureComparator
   :members:

.. autoclass:: BandStructureComparisonResult
   :members:

.. autoclass:: BandStructureComparisonOutcome
   :members:

.. autoclass:: BandStructureComparisonIssue

.. autoclass:: BandStructureComparisonIssueCode
   :members:
