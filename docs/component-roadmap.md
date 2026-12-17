# LLM Cheap Filter component roadmap

This page is the source-owned roadmap for `llm-cheap-filter`. The machine-readable component
truth is [`component.yaml`](../component.yaml). The public ecosystem order and
cross-repository phases belong to the
[Agentic Security Harness ecosystem roadmap](https://github.com/krivonosoff161/agentic-security-harness/blob/main/docs/ecosystem-roadmap.md).

## Current state

- Kind: `support_adapter`.
- Integration: `standalone`; Harness does not discover or invoke this package as an extension.
- Package: public distribution `llm-cheap-filter==0.2.0`. Published Harness `v1.4.0`
  first exposed it through the passive `filter` extra; current Harness `1.14.2`
  retains the exact pin in its [package extras](https://github.com/krivonosoff161/agentic-security-harness/blob/v1.14.2/pyproject.toml).
  Harness still does not invoke caller-supplied
  model functions.
- Python: `>=3.9`.
- Platforms: Linux and Windows are both supported and tested in CI.
- Authority: `none`.

The package owns deterministic prefiltering, explicit cheap-to-chief escalation, and offline
calibration arithmetic. It is not a security control, correctness oracle, provider client, or
trust source. A cheap-model result cannot lower a deterministic guard decision.

The current release also owns the
[`Triage Batch Receipt V1`](triage-batch-receipt.md): a canonical digest-only accounting
projection over a completed report. It performs no provider call and carries
`authority=none` plus `may_lower_security_decision=false`.
The component manifest declares this source-owned contract with the closed ecosystem direction
`provides`; consumers may validate the receipt but gain no execution authority from it.

## Component-owned documents

- [`README.md`](../README.md): public front door and callable contract.
- [`project-map.md`](project-map.md): implementation and maintainer map.
- [`calibration-replay.md`](calibration-replay.md): labeled replay and error accounting.
- [`triage-batch-receipt.md`](triage-batch-receipt.md): canonical terminal-stage and
  loss-accounting contract.
- [`use-cases.md`](use-cases.md): supported workflows and non-goals.

## Historical portfolio snapshots

The following digest-bound files are preserved as historical evidence. They describe an
earlier private-product portfolio projection and no longer own current ecosystem status:

- `docs/security-portfolio-roadmap.md`;
- `docs/security-portfolio-roadmap-public.yaml`;
- `docs/security-portfolio-roadmap-contract.json`.

They grant no operational authority. Current cross-repository status comes from the Harness
ecosystem roadmap; this repository owns only its support-adapter facts.

## Ordered next gates

1. **Public integration released.** Harness pins the source-owned triage receipt and
   dependency coordinate while keeping model callables caller-supplied.
2. Keep the exact tested `llm-cheap-filter` artifacts and Harness dependency pin aligned.
3. Add an explicit Harness adapter entry point only if the built-in receipt-auditor boundary
   is insufficient; installation must not invoke model callables.
4. Bind calibration evidence to versioned datasets and declared thresholds.
5. Pin supported Harness API and package compatibility ranges.
6. Keep integration `standalone` unless a later explicit adapter contract justifies
   promotion; source conformance alone does not change integration status.
