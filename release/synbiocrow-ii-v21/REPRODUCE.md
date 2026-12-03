# Reproduce the SynBioCrow II freeze

## Verify the frozen artifacts

Fetch the V21 archival deposition ZIP, then verify its SHA-256 against the delivered checksum list. Extract the archive into a clean directory. Run the included verifier before examining its contents.

```bash
python release/verify_deposition.py SynBioCrow_II_V21_ARCHIVAL_DEPOSIT.zip
```

Use the source archive and notebook under original_releases/V20. Their SHA-256 values must match release/freeze_manifest.json. The notebook name still identifies V20 because its bytes are preserved. The archive contains V15 through V20 artifacts, original protocol locks, logs, negative results, compiled evidence and software recovery histories. Each original ALL_OUTPUTS bundle has its own manifest.

## Verify existing results and regressions

Use Python 3.12 and ENVIRONMENT.md. Extract the final source archive. The regression test can use the pinned iML1515 model bundled in validation/native_case_cache/iML1515.xml.gz.

```bash
python -c "from gzip import decompress; from pathlib import Path; Path('iML1515.freeze.xml').write_bytes(decompress(Path('validation/native_case_cache/iML1515.xml.gz').read_bytes()))"
SYNBIOCROW_TEST_SBML="$PWD/iML1515.freeze.xml" python -m unittest discover -s tests -v
```

The manifest identifies the SBML hash under ENVIRONMENT.md. The optional historical MIBK test still requires the original 76-member fresh archive. The recorded freeze run used the same pinned iML1515 bytes. The regression suite contains short model checks. Native engine executions and production flux sweeps were not repeated for the freeze.

## Repeat individual registered experiments

Use each archive's own reproduction instructions and the matching source and notebook from original_releases. V15 uses the frozen V14.1 source. V18 and V20 each retain the originally registered source inside their result archives as well as the final milestone source. V20 records both the software failure and the selective checkpoint resume. Preserve those distinctions if reproducing results. Consult the per-case provenance before treating any live retrieval or fresh calculation as comparable with a cached replay.

Publication tables are in release. The reaction coverage figure is in figures, with its source values in release/reaction_coverage_data.csv. Do not aggregate cohorts with shared cases or score modes that used distinct criteria.
