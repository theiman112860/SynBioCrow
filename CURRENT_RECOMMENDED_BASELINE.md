# CURRENT RECOMMENDED SYNBIOCROW BASELINE — 2026-11-30

> **Status: RECOMMENDED CANDIDATE / NOT SCIENTIFICALLY CERTIFIED.**
> This file is the canonical "which version do we use?" pointer. Do not infer that the current development branch or any earlier notebook supersedes this record.

## Use these two components, not an older one-off notebook

1. **Operational engine execution:** `SynBioCrow_AUTONOMOUS_MASTER.ipynb` + matching `SynBioCrow_AUTONOMOUS_MASTER_SOURCE.zip` (the established six-native-engine baseline). Preserve this functioning controller; ChemEnzy remote access was subsequently restored via the mirror.
2. **Current scientific integration:** `SynBioCrow_AUTONOMOUS_MASTER_V2_2.ipynb` + matching `SynBioCrow_AUTONOMOUS_MASTER_V2_2_SOURCE.zip`. This is the **current recommended downstream integration stage**, **not** a fully integrated replacement for the operational execution notebook.

**Published candidate release:** [synbiocrow-master-v2.2-candidate.1](https://github.com/theiman112860/SynBioCrow/releases/tag/synbiocrow-master-v2.2-candidate.1) (published 2026-11-30; pre-release). All three exact assets are attached and GitHub's SHA-256 asset digests match the manifest below. The notebook and SOURCE ZIP are **release assets**, not committed source-tree files. The release tag currently resolves to commit `e2b5b6dc783c2c44b45365a5df424df95fad6704` (`develop/2.4` snapshot), **not** this documentation branch; use the release assets and this canonical pointer for the V2.2 integration baseline.

## Frozen evidence and checksums

| Artifact | SHA-256 |
| --- | --- |
| `SynBioCrow_AUTONOMOUS_MASTER_V2_2.ipynb` | `f20889e9204c5d81dedae1a9e4eb62cfe0a8ac07c559371746b6a4819203c60e` |
| `SynBioCrow_AUTONOMOUS_MASTER_V2_2_SOURCE.zip` | `8c9961dca47d42549414313b8490417aafe1f350106c8f0fca8df89b4ae041fe` |
| `SynBioCrow_MASTER_V2_2_ALL_OUTPUTS.zip` | `0f9d3407b6a40000203b21c0586557522a51548d46a1c172a22b5880992d1c11` |

Latest uploaded run: `SynBioCrow_MASTER_V2_2_ALL_OUTPUTS.zip`, with `summary.json` and `execution.log`.

- Status: `CANDIDATE_INTEGRATION_NOT_SCIENTIFIC_CERTIFICATION`
- 216 preserved baseline edges; 81 ChemEnzy routes; 109 reaction occurrences; 74 unique ChemEnzy reactions
- 74 structurally valid unique reactions; 11 strictly heavy-atom/charge-balanced unique reactions
- 9 new candidate edges admitted; **225 merged candidate edges**; 0 certified pathways; 0 processing errors
- Baseline input SHA-256: `199b0e5a2cf29168e322f3324145234293ba1ec014b6d72abdb6284f7bf0af05`
- ChemEnzy input SHA-256: `f8f7dcb98520c7065870053b5a91e918de2057ff25aed22014ed8f7ebaedc08c`
- Unbalanced/incomplete reactions retained in `quarantined_reactions.json`, not silently deleted.

## What is working / what is not

- Six native engines previously produced outputs under the existing operational master.
- ChemEnzy completed a hosted job and **81 routes were retrieved via the mirror**; local fallback was not needed for that run.
- V2.2 downstream integration reproducibly merged 9 candidate edges into the 216-edge graph.
- Valid SMILES and strict heavy-atom/charge balance do **not** prove reaction direction, biochemical feasibility, full atom/cofactor balance, enzyme assignment, target-connected pathways, host compatibility, or construct readiness.
- Full end-to-end unified automation, interruption/resume regression, content-addressed evidence reuse across all stages, and scientific certification **remain open**.

## Anti-reinvention protocol

1. **Inventory first.** Read this file, `AGENTS.md`, existing failure ledgers, and the frozen run summaries before coding.
2. **Reuse verified artifacts.** Match the SHA-256 checksums and reuse cached engine results. Never rerun six successful engines solely because a downstream parser changes.
3. **No changes to frozen/working controllers or branches.** Develop additively on an isolated branch; require regression checks and rollback before any merge.
4. **One master workflow is the goal.** Do not produce one-off notebooks as a routine repair mechanism.
5. **Never silently convert process exit 0 into scientific success.** Preserve remote job IDs, raw responses, exit codes, native outputs, failure classification, and checkpoint lineage.
6. **Gate new evidence.** Keep candidate, quarantined, and certified reaction/pathway counts distinct. Never claim a scientifically certified pathway without explicit evidence.
7. **Deliver Colab notebook and SOURCE ZIP separately.** SOURCE-only upload, bounded Drive lookup, heartbeat/progress, resume/rescue, and automatic ALL_OUTPUTS download.

## Next acceptance gates

- **DONE (GitHub asset metadata):** all three exact V2.2 artifacts published as pre-release assets; GitHub reports the expected SHA-256 values. **Still useful:** perform an independent download-and-hash readback before any future promotion.
- Link the established operational controller to the scientific integration stage without changing six working engine implementations.
- Add deterministic replay and cache invalidation tests for identical input hashes; test interrupted resume and failures.
- Verify ChemEnzy route direction, cofactor-aware balance, and target connectivity; then proceed to enzyme/host/construct evidence.
- Candidate pre-release is published; only after these gates pass promote a separately tagged scientifically qualified release. The current candidate release is **not marked immutable** by GitHub.

**Promotion rule:** This document is a recommendation pointer, not an authorization to overwrite the frozen seven-engine baseline or to certify scientific pathways.
