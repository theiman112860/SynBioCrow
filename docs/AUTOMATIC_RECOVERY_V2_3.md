# V2.3 automatic zero-upload archived replay

This additive companion downloads the exact three published V2.2 assets from GitHub Releases and checks their SHA-256 digests. No manual upload or historical ZIP search is required for **archived evidence replay**: the released ALL_OUTPUTS already contains the complete 225-edge candidate graph and 81-route summary. The notebook caches verified assets and replay checkpoint in Drive and produces a new ALL_OUTPUTS ZIP.

Local offline tests: INTERRUPTED -> REPLAY_PASS -> CACHE_HIT; corrupted checkpoint -> REPLAY_PASS, with zero native engine calls. These verify archived candidate evidence and do not recompute ChemEnzy reaction admission from original raw remote outputs; that stronger scientific recomputation remains a separate gate. Do not claim scientific certification or unified seven-engine automation. Never mutate the existing controllers or release.
