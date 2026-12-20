# Zenodo publication audit

## Live record verified 2026-12-20

```text
latest version: 8.0.0
record:         25442142
version DOI:    10.5281/zenodo.25442142
concept DOI:    10.5281/zenodo.25312341
title:          spin covariance, principal symbols and strong hyperbolicity (Phases 11-12)
published:      2026-12-20
```

The versions endpoint lists 8.0.0 as the latest. No Phase 13 or Phase 14 version exists.

## Gap

- Included: Phases 11-12.
- Not included: Phases 13, 14, 14B, 14C, 14D and 14E.
- The concept DOI resolves to the 8.0.0 record.

## Release decision

**RELEASE BLOCKED.**

Specific blockers:

1. Phase 14 scientific gates are UNRESOLVED (physical action, nonzero-spin symbol, full EC hyperbolicity).
2. Phase 13/14 work is uncommitted in the working tree.
3. There is no validated, complete Phase 14 release bundle.
4. The local Phase 14 material contains partial and negative results that must be labelled as such, not packaged as validated conclusions.
5. No new Zenodo version was created or modified.

## What can be prepared later

A future release candidate should include the Phase 13/14 reports, verification scripts, test outputs, source register and an explicit unresolved-results section. It should preserve versions 1.0.0 through 8.0.0 and use the same concept DOI.
