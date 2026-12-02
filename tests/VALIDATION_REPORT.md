# v3.0.1 candidate validation — 2026-12-02

Base: proposed v3.0.0 overlay (GitHub v2.0.0 originally inspected at 416bbeb4ad6aaae278ac153628a150af91a83873). No GitHub writes.

## Observed results
- 12/12 structural checks passed.
- 10/10 deliberately seeded textual faults detected, including six from the earlier retest. Canaries and exact contract assertions are targeted, not general contradiction detection.
- 5/5 evaluation-harness tests passed using clearly labeled synthetic scores, not model answers. Missing transcripts and changed rubrics rejected; incomplete trials and critical failures block release.
- Prepared 108 text-only packets (27 scenario/profile combinations, two versions, two repeats) for each independent model. 0/108 independent trials executed. The blank grade sheet correctly reports pending, with no measured percentage. No model CLI/API credentials were available; no independent model invocation took place.
- Master 6,785 bytes (68.2% smaller than original v2.0.0 21,310 bytes). Quick Start text 1,930 characters vs v3.0.0 1,406. Increased size preserves standalone rules; may exceed some platforms' fields.

## Release gate
Structural and targeted mutation gates passed. Independent text-only behavioral evaluation and tool-enabled sandbox testing remain pending. Do not merge/publish as a validated release until the proposed behavioral gates in BEHAVIORAL_PROTOCOL.md pass. The thresholds and batch approval rules are design decisions for user review. The overlay preserves existing learning records and historical changelog on application; see AUDIT_AND_APPLY.md. It is not a complete clone.
