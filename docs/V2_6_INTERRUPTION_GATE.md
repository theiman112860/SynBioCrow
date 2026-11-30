# V2.6 read-only process interruption gate

Local validation 2026-11-30: V2.5 immutable raw ChemEnzy input and parser reused. An independent subprocess exited deliberately with status 73 after writing `in_progress.json`; subsequent subprocess recomputed 81 routes, 74 unique reactions, 9 admitted candidate edges, and 225 merged edges; third subprocess reported CACHE_HIT. Native engine calls: 0. Checkpoint key uses raw input and parser SHA-256; output file hashes are validated before reuse. Working engine/controller code was not changed.

V2.6 notebook and SOURCE ZIP are delivered as conversation artifacts, not committed to GitHub. **Not yet verified:** Colab runtime disconnection recovery, integration with actual native operational engine dispatch, and scientific pathway certification. This branch remains isolated and unmerged.
