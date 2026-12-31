# `ksdft2effmass.ksdft` package

The prospective `ksdft2effmass.ksdft` package owns representation-neutral
Kohn–Sham observation semantics. It remains distinct from calculator-native
records, workflow state, and physical interpretation beyond the accepted
Kohn–Sham contract.

```mermaid
flowchart LR
    calculators["ksdft2effmass.calculators"] --> ksdft["ksdft2effmass.ksdft"]
    integration["ksdft2effmass.integration.quantum_espresso"] --> ksdft
    analysis["ksdft2effmass.analysis"] --> ksdft
    ksdft -. forbidden .-> calculator_specific["calculator or integration packages"]
```

No page in this package identifies Kohn–Sham eigenvalues with a complete
many-body excitation spectrum. Architecture v2 does not yet select exact
internal modules or public wire exports.

[Magnetic evidence at the Quantum ESPRESSO boundary](magnetic-evidence.md)
proposes a separate observation contract and explains which interpretations
require additional provider evidence.
