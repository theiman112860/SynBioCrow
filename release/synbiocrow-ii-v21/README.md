# SynBioCrow II · V21 publication freeze

**Scientific implementation:** final V20 release candidate, including the checksum-verified vanillate annotation checkpoint repair. V21 adds release documentation, reproducibility instructions and consolidation of V15–V20 evidence. The scientific source and master notebook are byte-for-byte the final V20 artifacts. This freeze used archived scientific results and reran the regression suite.

## Demonstrated results

| Milestone | Recorded result |
| --- | --- |
| V15 | Five registered cases. Four reached a scientific decision and three agreed with the registered reference. The zeaxanthin coverage discrepancy and provider block are retained. |
| V16 | Nine of nine cases completed and eight agreed with registered outcomes. Retrieval recovery improved coverage. Zeaxanthin remained limited by the overlapping CDS representation. |
| V17 | All 12 cases completed and matched the V17 expectations. All four negative controls blocked. Published overlapping CDS coordinates and translations were preserved on unchanged deposited sequences. |
| V18 | Fresh erythritol runs produced 140 admitted reaction records and 136 distinct edges. The bounded search recorded 143 balanced target-producing route candidates and zero newly certified pathways. |
| V19 | Integration added 15 distinct edges for archived erythritol and 22 for fresh xylitol. No observed balanced target-producing route required edges from multiple engines. |
| V20 | The known two-step native threonine segment was independently verified. The fresh vanillate ensemble added one edge over the best engine, yielded zero balanced target-producing routes, and recovered two experimentally attributed reference links after checkpoint recovery. Orotate stopped at identity. |

These cohorts use different registrations and include carried-over controls and archival reanalyses. They cannot be pooled as independent observations. The evidence measures distinct reaction coverage, scoped biochemical support, archival sequence integrity and computational host behavior. No newly discovered complete pathway was certified. No novel insertion-ready genetic design or experimental production was demonstrated.

## Release artifacts

The exact source archive and notebook checksums, six original evidence archive checksums, checked-member counts and regression result are in [freeze_manifest.json](freeze_manifest.json). The archived release package contains the original releases, their benchmark outputs and the consolidated publication assets. The byte-preserved notebook is provided here. The complete checksum-verified artifacts are retained in the author's [V21 archival folder](https://drive.google.com/drive/folders/1dmVwWpGzH65Zprwj9egXpyrJuR1sZ-i_) under its existing access controls.

- [Reproduction instructions](REPRODUCE.md)
- [Dependencies, engine versions, models and reference snapshots](ENVIRONMENT.md)
- [Scientific and software limitations](LIMITATIONS.md)
- [Cohort and case tables](benchmark_cohorts.csv) and [case-level CSV](benchmark_cases.csv)
- [Reaction coverage figure data](reaction_coverage_data.csv) and [V20 evidence outcomes](v20_outcomes.csv)
- [Threonine host model trade-offs](threonine_host_model.csv) and [original archive inventory](archive_inventory.csv)

The 95-test freeze suite recorded 94 passes and one archive-dependent skip. The repository root and existing development lines are outside the release commit.
