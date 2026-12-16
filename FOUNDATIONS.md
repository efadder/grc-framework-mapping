# GRC Framework Mapping

Evidence-focused crosswalk for CIS Controls, NIST CSF, ISO/IEC 27001 and NIST SP 800-53.

**Question** · Can one evidence request support multiple assurance reviews without overstating coverage?

Open [mapping.csv](mapping.csv) or query it locally with Python 3.10+.

```bash
python lookup.py
python lookup.py PR.AA-05
python lookup.py 8.15
python -m unittest -v
```

The crosswalk covers ten operational objectives. Each row is a **partial, analyst-proposed relationship** between specific identifiers. Identifiers are stored as strings. Import CSV columns as text to preserve formatting. The project does not reproduce the standards or calculate compliance percentages.

## Example · Privileged authentication

For IAM-01, request an assignment inventory, enforcement configuration and a sample of sign-ins. Match the population and period before reusing an artifact. A screenshot showing one successful challenge says nothing about excluded administrators. Record exceptions and verify compensating controls. The same evidence may inform authentication outcomes in several frameworks while leaving distinct requirements untested.

## Review procedure

1. Establish applicable framework editions, regulatory scope and the control owner.
2. Compare the underlying requirements with each proposed link. Mark gaps and document rejected links.
3. Complete one [evidence record](evidence.md) per assertion. Keep sensitive artifacts in a controlled system.
4. Have a second reviewer validate operation over the period. Revisit on scope, edition or implementation change.

## Sources and boundaries

- [CIS Controls v8.1](https://www.cisecurity.org/controls/cis-controls-navigator) — safeguard identifiers
- [NIST CSF 2.0](https://doi.org/10.6028/NIST.CSWP.29) — subcategory identifiers
- [ISO/IEC 27001:2022](https://www.iso.org/standard/82875.html) — Annex A references, verify against the licensed edition and Statement of Applicability
- [NIST SP 800-53 Rev. 5](https://doi.org/10.6028/NIST.SP.800-53r5) — control identifiers

Independent educational work. No endorsement, certification or one-to-one equivalence is implied.

---
[João Melo](https://github.com/efadder) · [Security portfolio](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
