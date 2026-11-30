# SynBioCrow V2.5 — independent archived raw-route replay

Isolated branch; no changes to frozen engines or operational controller.

Recovered original `MASTER_V2_REMOTE_LOCAL_01_ALL_OUTPUTS.zip` (SHA-256 `4e8b1436b2ac81dd61605667378c87124bd397fff7354c683188741a63bf5f47`). Reused the exact released `chem_graph_integration.py` (SHA-256 `962edc46525d3cd6c26be400f13ebc338f297bf4c1ae87aa2bd959ef9aa7bdab`). Raw ChemEnzy route JSON and baseline graph digests match the frozen V2.2 summary.

Local full reparse: 81 routes, 109 reaction occurrences, 74 unique, 11 strictly balanced, 9 new candidate edges, 225 merged edges, zero errors, zero certified pathways, zero native engine calls. All six regenerated JSON files were compared structurally with the frozen V2.2 ALL_OUTPUTS and matched exactly.

V2.5 notebook embeds this **historical input** and released parser as immutable, hash-verified data/code to eliminate manual uploads. Local simulated interruption -> rerun PASS -> cache hit PASS; live Colab and remote reference download not yet tested. Scientific certification and operational seven-engine integration remain open.

Do not merge this branch without human approval. The downloadable V2.5 notebook and SOURCE archive are conversation artifacts, not yet published GitHub release assets.
